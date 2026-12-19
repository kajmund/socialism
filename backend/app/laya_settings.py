"""Settings for the optional Tabular Review Laya verification pass (off by default).

Kept as a nested settings model so ``backend/app/config.py`` stays the single
source of truth without growing; env overrides use the nested pydantic-settings
form (``TABULAR_REVIEW_LAYA__CHECKPOINT`` etc.).
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class TabularReviewLayaSettings(BaseModel):
    # Laya checkpoint directory (model.safetensors + questions.json). Empty = not
    # configured; the verification endpoint then returns 409. Needs `--extra laya`.
    checkpoint: str = ""
    device: Literal["cpu", "cuda", "mps"] = "cpu"
    # Minimum P(SUPPORTS) for a verdict. Provisional: tuned for C4 on Swedish
    # ContractForge candidates, not on this app's embedder or TextUnits.
    threshold: float = Field(default=0.10, gt=0.0, lt=1.0)
    batch_size: int = Field(default=32, ge=1, le=512)

    @field_validator("checkpoint")
    @classmethod
    def require_usable_checkpoint(cls, value: str) -> str:
        path = value.strip()
        if not path:
            return ""
        if not (Path(path) / "model.safetensors").is_file():
            raise ValueError(f"Laya checkpoint has no model.safetensors: {path}")
        if importlib.util.find_spec("laya") is None:
            raise ValueError("Laya checkpoint is configured but the `laya` extra is not installed")
        return path
