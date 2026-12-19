"""Laya verification pass: pure core with a fake scorer, plus DB-connection release.

Boundary mocked: no model is loaded, `laya` is never imported. Live C4 numbers are
measured separately (docs/architecture/tabular-review-laya-verification.md).
"""

from __future__ import annotations

import asyncio
import threading

import pytest
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.database.base import Base
from app.database.models import CanonicalDocumentRecord, DocumentVersionRecord, Kund, UserAccount
from app.database.tabular_review import (
    TabularReview,
    TabularReviewCandidate,
    TabularReviewCell,
    TabularReviewCellEvent,
    TabularReviewColumn,
    TabularReviewRow,
)
from app.laya_settings import TabularReviewLayaSettings
from app.services.tabular_review.laya_scoring import (
    CONFIRMS,
    NO_CANDIDATES,
    NO_SUPPORT,
    SUGGESTS_OTHER,
    CellCandidates,
    RelationScores,
    claim_for,
    verify_cells,
)
from app.services.tabular_review.laya_verification import (
    LAYA_VERIFICATION_ACTION,
    verify_review,
)

CUSTOMER_ID = 11
SCOPE = {"scope_type": "customer", "scope_key": f"customer:{CUSTOMER_ID}", "customer_id": CUSTOMER_ID}


class FakeScorer:
    model_id = "fake:1"

    def __init__(self, table: dict[str, float]):
        self.table = table
        self.calls = 0

    def score(self, pairs):
        self.calls += 1
        return [RelationScores(self.table[text], 0.0, 1 - self.table[text]) for _, text in pairs]


class BlockingScorer:
    """Blocks inside asyncio.to_thread until the test releases it."""

    model_id = "blocking:1"

    def __init__(self, supports: float):
        self.supports = supports
        self.started = threading.Event()
        self.release = threading.Event()

    def score(self, pairs):
        self.started.set()
        assert self.release.wait(5), "test never released the scorer"
        return [RelationScores(self.supports, 0.0, 1 - self.supports) for _ in pairs]


def _cell(cell_id, selected, *texts):
    return CellCandidates(cell_id, claim_for("Uppsägningstid"), selected, tuple((t, t) for t in texts))


def test_claim_matches_trained_format():
    assert claim_for("Uppsägningstid.") == "Avtalet anger uppsägningstid."
    assert claim_for(" Ansvarsbegränsning ") == "Avtalet anger ansvarsbegränsning."


def test_verdicts_from_one_batched_call():
    scorer = FakeScorer({"a": 0.9, "b": 0.2, "c": 0.3, "d": 0.8, "e": 0.01})
    cells = [_cell(1, "a", "a", "b"), _cell(2, "c", "c", "d"), _cell(3, "e", "e"), _cell(4, None)]
    out = verify_cells(cells, scorer, threshold=0.5)
    assert scorer.calls == 1
    assert [out[i]["verdict"] for i in (1, 2, 3, 4)] == [
        CONFIRMS,
        SUGGESTS_OTHER,
        NO_SUPPORT,
        NO_CANDIDATES,
    ]
    assert out[2]["suggested_text_unit_id"] == "d"
    assert out[3]["suggested_text_unit_id"] is None
    assert out[1]["model_id"] == "fake:1" and out[1]["threshold"] == 0.5
    assert [c["p_supports"] for c in out[1]["candidates"]] == [0.9, 0.2]


def test_no_cells_means_no_scorer_call():
    scorer = FakeScorer({})
    assert verify_cells([], scorer, threshold=0.5) == {}
    assert scorer.calls == 0


def test_short_scorer_output_fails_loudly():
    class Short(FakeScorer):
        def score(self, pairs):
            return []

    with pytest.raises(RuntimeError, match="0 scores for 1 pairs"):
        verify_cells([_cell(1, "a", "a")], Short({}), threshold=0.5)


def test_settings_reject_missing_checkpoint(tmp_path):
    assert TabularReviewLayaSettings().checkpoint == ""
    with pytest.raises(ValidationError, match="model.safetensors"):
        TabularReviewLayaSettings(checkpoint=str(tmp_path))


@pytest.fixture
async def review_db(tmp_path):
    """One-connection pool: accidental connection retention times out visibly."""
    engine = create_async_engine(
        f"sqlite+aiosqlite:///{tmp_path / 'laya.db'}", pool_size=1, max_overflow=0, pool_timeout=0.3
    )
    factory = async_sessionmaker(engine, expire_on_commit=False)
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    try:
        yield factory
    finally:
        await engine.dispose()


async def _filled_review(factory) -> int:
    """A review with one SSR-filled cell: selected unit-1, candidates unit-1 and unit-2."""
    async with factory() as session:
        session.add(Kund(id=CUSTOMER_ID, name="Acme", slug="acme", available_modules=["tabular_review"]))
        session.add(UserAccount(id="user-1", email="u@test.local", role="user", kund_id=CUSTOMER_ID))
        session.add(
            CanonicalDocumentRecord(
                id="doc-1", **SCOPE, source_type="upload", canonical_uri="doc://1", title="Avtal", extra={}
            )
        )
        session.add(
            DocumentVersionRecord(
                id="ver-1", **SCOPE, document_id="doc-1", content_hash="h", mime_type="text/plain", extra={}
            )
        )
        review = TabularReview(customer_id=CUSTOMER_ID, created_by_user_id="user-1", name="R", filter_json={})
        session.add(review)
        await session.flush()
        column = TabularReviewColumn(
            review_id=review.id, title="Uppsägning", anchor_set_id="set-1", label="uppsagning"
        )
        row = TabularReviewRow(
            review_id=review.id, document_id="doc-1", document_version_id="ver-1", title="Avtal"
        )
        session.add_all([column, row])
        await session.flush()
        cell = TabularReviewCell(
            review_id=review.id,
            row_id=row.id,
            column_id=column.id,
            status="hit",
            similarity=0.71,
            text_unit_id="unit-1",
            exact_text="Avtalet kan sägas upp med tre månaders uppsägningstid.",
        )
        session.add(cell)
        await session.flush()
        for rank, (unit, text) in enumerate(
            [("unit-1", cell.exact_text), ("unit-2", "Leverans sker inom 30 dagar.")], start=1
        ):
            session.add(
                TabularReviewCandidate(
                    cell_id=cell.id, rank=rank, text_unit_id=unit, exact_text=text, similarity=0.7
                )
            )
        await session.commit()
        return review.id


async def _probe(factory) -> None:
    async with factory() as session:
        assert await session.scalar(select(Kund.id).where(Kund.id == CUSTOMER_ID)) == CUSTOMER_ID


async def _cell_row(factory) -> TabularReviewCell:
    async with factory() as session:
        return (await session.execute(select(TabularReviewCell))).scalar_one()


async def _events(factory) -> list[TabularReviewCellEvent]:
    async with factory() as session:
        stmt = select(TabularReviewCellEvent).where(
            TabularReviewCellEvent.action == LAYA_VERIFICATION_ACTION
        )
        return list((await session.execute(stmt)).scalars().all())


async def test_connection_is_released_while_scorer_runs(review_db):
    """One-connection pool: another session must be acquirable while scoring is pending."""
    factory = review_db
    review_id = await _filled_review(factory)
    before = await _cell_row(factory)
    scorer = BlockingScorer(supports=0.9)
    task = asyncio.create_task(
        verify_review(factory, review_id, customer_id=CUSTOMER_ID, scorer=scorer, threshold=0.1)
    )
    assert await asyncio.to_thread(scorer.started.wait, 5)
    await _probe(factory)
    scorer.release.set()
    result = await task

    assert result.summary() == {"cells": 1, "stale_cells": 0, "verdicts": {CONFIRMS: 1}}
    [event] = await _events(factory)
    assert event.payload["suggested_text_unit_id"] == "unit-1"
    assert [c["text_unit_id"] for c in event.payload["candidates"]] == ["unit-1", "unit-2"]
    assert event.payload["claim"] == "Avtalet anger uppsägning."
    after = await _cell_row(factory)
    assert (after.status, after.similarity, after.text_unit_id, after.review_state, after.locked) == (
        before.status,
        before.similarity,
        before.text_unit_id,
        before.review_state,
        before.locked,
    )


async def test_cell_changed_during_scoring_is_not_recorded(review_db):
    factory = review_db
    review_id = await _filled_review(factory)
    scorer = BlockingScorer(supports=0.9)
    task = asyncio.create_task(
        verify_review(factory, review_id, customer_id=CUSTOMER_ID, scorer=scorer, threshold=0.1)
    )
    assert await asyncio.to_thread(scorer.started.wait, 5)
    async with factory() as session:
        cell = (await session.execute(select(TabularReviewCell))).scalar_one()
        cell.text_unit_id = None
        await session.commit()
    scorer.release.set()
    result = await task

    assert result.summary() == {"cells": 0, "stale_cells": 1, "verdicts": {}}
    assert await _events(factory) == []


async def test_foreign_customer_cannot_verify(review_db):
    review_id = await _filled_review(review_db)
    with pytest.raises(ValueError, match="review_not_found"):
        await verify_review(
            review_db, review_id, customer_id=CUSTOMER_ID + 1, scorer=FakeScorer({}), threshold=0.1
        )
