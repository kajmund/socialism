"""Laya verification pass over a filled Tabular Review. DB glue only.

Reads the stored SSR candidates, releases the connection, scores off the event loop,
then records one `laya_verification` event per cell in a new short transaction. Never
changes cell status, similarity, selected clause, review state or locks.
"""

from __future__ import annotations

import asyncio
import threading
from collections import Counter
from dataclasses import dataclass
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.config import settings
from app.services.tabular_review.laya_scoring import (
    CellCandidates,
    LayaCheckpointScorer,
    RelationScorer,
    claim_for,
    verify_cells,
)
from app.services.tabular_review.store import get_review, record_event

LAYA_VERIFICATION_ACTION = "laya_verification"
SessionFactory = async_sessionmaker[AsyncSession]

_scorer: LayaCheckpointScorer | None = None
_scorer_lock = threading.Lock()


def get_laya_scorer() -> LayaCheckpointScorer:
    """One scorer per process. Blocking (hash + model load): call via asyncio.to_thread."""
    global _scorer
    config = settings.tabular_review_laya
    if not config.checkpoint:
        raise RuntimeError("tabular_review_laya.checkpoint is not configured")
    with _scorer_lock:
        if _scorer is None:
            _scorer = LayaCheckpointScorer(
                config.checkpoint, device=config.device, batch_size=config.batch_size
            )
        return _scorer


@dataclass(frozen=True)
class VerificationResult:
    payloads: dict[int, dict[str, Any]]
    stale_cell_ids: tuple[int, ...]

    def summary(self) -> dict[str, Any]:
        return {
            "cells": len(self.payloads),
            "stale_cells": len(self.stale_cell_ids),
            "verdicts": dict(Counter(p["verdict"] for p in self.payloads.values())),
        }


def _snapshot(cell) -> tuple[str | None, tuple[str, ...]]:
    return cell.text_unit_id, tuple(candidate.text_unit_id for candidate in cell.candidates)


async def _load_cells(
    factory: SessionFactory, review_id: int, customer_id: int
) -> list[CellCandidates]:
    async with factory() as session:
        review = await get_review(session, review_id)
        if review is None or review.customer_id != customer_id:
            raise ValueError("review_not_found")
        titles = {column.id: column.title for column in review.columns}
        cells = [
            CellCandidates(
                cell_id=cell.id,
                claim=claim_for(titles[cell.column_id]),
                selected_text_unit_id=cell.text_unit_id,
                candidates=tuple((c.text_unit_id, c.exact_text) for c in cell.candidates),
            )
            for cell in review.cells
        ]
        await session.rollback()
    return cells


async def _record(
    factory: SessionFactory,
    review_id: int,
    cells: list[CellCandidates],
    payloads: dict[int, dict[str, Any]],
) -> VerificationResult:
    """Persist events; skip cells whose selection or candidates changed while scoring."""
    scored = {
        cell.cell_id: (cell.selected_text_unit_id, tuple(unit for unit, _ in cell.candidates))
        for cell in cells
    }
    recorded: dict[int, dict[str, Any]] = {}
    stale: list[int] = []
    async with factory() as session:
        review = await get_review(session, review_id)
        if review is None:
            raise ValueError("review_not_found")
        for cell in review.cells:
            if cell.id not in payloads:
                continue
            if _snapshot(cell) != scored[cell.id]:
                stale.append(cell.id)
                continue
            await record_event(
                session,
                cell,
                actor_user_id="system",
                action=LAYA_VERIFICATION_ACTION,
                payload=payloads[cell.id],
            )
            recorded[cell.id] = payloads[cell.id]
        await session.commit()
    stale.extend(set(payloads) - set(recorded) - set(stale))  # cells deleted meanwhile
    return VerificationResult(payloads=recorded, stale_cell_ids=tuple(sorted(stale)))


async def verify_review(
    factory: SessionFactory,
    review_id: int,
    *,
    customer_id: int,
    scorer: RelationScorer,
    threshold: float,
) -> VerificationResult:
    cells = await _load_cells(factory, review_id, customer_id)
    payloads = await asyncio.to_thread(verify_cells, cells, scorer, threshold=threshold)
    return await _record(factory, review_id, cells, payloads)
