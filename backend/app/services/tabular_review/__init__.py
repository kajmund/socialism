"""SSR-filled Tabular Review. No Jev, SWE, or value extraction.

Optional: `laya_verification` records C4 verdicts on filled cells as events only.
"""

from app.services.tabular_review.ranking import decide_cell, rank_candidates, score_document_column
from app.services.tabular_review.types import CellDecision, RankedCandidate

__all__ = [
    "CellDecision",
    "RankedCandidate",
    "decide_cell",
    "rank_candidates",
    "score_document_column",
]
