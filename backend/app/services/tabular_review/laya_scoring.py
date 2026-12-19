"""Laya verification core for Tabular Review cells. No database, no app imports.

Verification of an existing cell, not a fill path (docs/specs/tabular-review-later-phases.md).
Every stored SSR candidate of a cell is scored against the claim "Avtalet anger <column title>."
and the cell gets a verdict:

  confirms        the SSR-selected clause has the highest P(SUPPORTS) and it is >= threshold
  suggests_other  another candidate has the highest P(SUPPORTS) and it is >= threshold
  no_support      no candidate reaches the threshold
  no_candidates   the cell has no stored candidates
"""

from __future__ import annotations

import hashlib
import json
import threading
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

CONFIRMS = "confirms"
SUGGESTS_OTHER = "suggests_other"
NO_SUPPORT = "no_support"
NO_CANDIDATES = "no_candidates"


@dataclass(frozen=True)
class RelationScores:
    supports: float
    contradicts: float
    insufficient: float


class RelationScorer(Protocol):
    """Scores (claim, evidence) pairs. `model_id` must identify the exact weights."""

    model_id: str

    def score(self, pairs: Sequence[tuple[str, str]]) -> list[RelationScores]: ...


@dataclass(frozen=True)
class CellCandidates:
    cell_id: int
    claim: str
    selected_text_unit_id: str | None
    candidates: tuple[tuple[str, str], ...]  # (text_unit_id, exact_text) in SSR rank order


def claim_for(column_title: str) -> str:
    """The claim format the Tabular Review checkpoint (C4) was trained on.

    This is the model's input format, not an LLM prompt, so it lives in code.
    """
    term = column_title.strip().rstrip(".")
    return f"Avtalet anger {term[:1].lower()}{term[1:]}."


def cell_verdict(
    cell: CellCandidates, scores: Sequence[RelationScores], *, threshold: float
) -> dict[str, Any]:
    """Event payload for one cell. The best candidate has the highest P(SUPPORTS)."""
    if not cell.candidates:
        return {
            "verdict": NO_CANDIDATES,
            "claim": cell.claim,
            "suggested_text_unit_id": None,
            "candidates": [],
        }
    best = max(range(len(scores)), key=lambda index: scores[index].supports)
    best_unit = cell.candidates[best][0]
    if scores[best].supports < threshold:
        verdict = NO_SUPPORT
    elif best_unit == cell.selected_text_unit_id:
        verdict = CONFIRMS
    else:
        verdict = SUGGESTS_OTHER
    return {
        "verdict": verdict,
        "claim": cell.claim,
        "suggested_text_unit_id": None if verdict == NO_SUPPORT else best_unit,
        "candidates": [
            {
                "text_unit_id": unit_id,
                "p_supports": round(score.supports, 6),
                "p_contradicts": round(score.contradicts, 6),
                "p_insufficient": round(score.insufficient, 6),
            }
            for (unit_id, _), score in zip(cell.candidates, scores, strict=True)
        ],
    }


def verify_cells(
    cells: Sequence[CellCandidates], scorer: RelationScorer, *, threshold: float
) -> dict[int, dict[str, Any]]:
    """One batched scorer call for every candidate of every cell; payload per cell id."""
    pairs = [(cell.claim, text) for cell in cells for _, text in cell.candidates]
    flat = scorer.score(pairs) if pairs else []
    if len(flat) != len(pairs):
        raise RuntimeError(f"scorer returned {len(flat)} scores for {len(pairs)} pairs")
    payloads: dict[int, dict[str, Any]] = {}
    offset = 0
    for cell in cells:
        scores = flat[offset : offset + len(cell.candidates)]
        offset += len(cell.candidates)
        payload = cell_verdict(cell, scores, threshold=threshold)
        payloads[cell.cell_id] = {**payload, "model_id": scorer.model_id, "threshold": threshold}
    return payloads


class LayaCheckpointScorer:
    """Local Laya checkpoint (optional extra `laya`). `model_id` includes the weights' SHA-256."""

    def __init__(self, checkpoint: str, *, device: str, batch_size: int) -> None:
        import laya  # optional extra, imported only when verification is configured

        path = Path(checkpoint)
        weights = path / "model.safetensors"
        if not weights.is_file():
            raise RuntimeError(f"Laya checkpoint has no model.safetensors: {checkpoint}")
        self.model_id = f"laya:{path.name}:sha256:{_sha256(weights)}"
        self._questions = json.loads((path / "questions.json").read_text(encoding="utf-8"))
        self._agent = laya.load(str(path), device=device)
        self._batch_size = batch_size
        self._lock = threading.Lock()  # one shared model; concurrent requests score in turn

    def score(self, pairs: Sequence[tuple[str, str]]) -> list[RelationScores]:
        states = [{"proposition": claim, "evidence": evidence} for claim, evidence in pairs]
        with self._lock:
            results = self._agent.predict_batch(
                states, self._questions, batch_size=self._batch_size, sort_by_length=True
            )
        return [_relation_scores(result) for result in results]


def _relation_scores(result: dict[str, Any]) -> RelationScores:
    probabilities = result["answers"]["relation"]["probabilities"]
    return RelationScores(
        supports=float(probabilities["SUPPORTS"]),
        contradicts=float(probabilities["CONTRADICTS"]),
        insufficient=float(probabilities["INSUFFICIENT"]),
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()
