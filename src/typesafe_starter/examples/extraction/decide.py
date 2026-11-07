"""Truth table: extraction judgments -> normalize / none / review.

| total_present | total_span              | action                          |
|---------------|-------------------------|---------------------------------|
| < NOUL_NO     | (ignored)               | none_found                      |
| mid-band      | (ignored)               | review                          |
| >= NOUL_YES   | span in candidates      | take + normalize that exact span|
| >= NOUL_YES   | span not in candidates  | review (model invented a value) |
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import Decimal
from typing import Literal

from .questions import NOUL_NO, NOUL_YES

ActionKind = Literal["take", "none_found", "review"]


@dataclass(frozen=True)
class ExtractionJudgments:
    total_present: float
    chosen_span: str
    candidates: tuple[str, ...]


@dataclass(frozen=True)
class ExtractionDecision:
    action: ActionKind
    reason: str
    raw_span: str | None = None
    normalized: Decimal | None = None


def normalize_usd_span(span: str) -> Decimal:
    """Copy the chosen span and parse US-style grouping/decimal in code."""
    return Decimal(re.sub(r"[^\d.]", "", span))


def decide(j: ExtractionJudgments) -> ExtractionDecision:
    """Map presence + chosen span to take / none_found / review."""
    if j.total_present < NOUL_NO:
        return ExtractionDecision(action="none_found", reason="value_absent")
    if j.total_present < NOUL_YES:
        return ExtractionDecision(action="review", reason="presence_unsettled")
    if j.chosen_span not in j.candidates:
        return ExtractionDecision(
            action="review",
            reason="span_not_in_candidates",
            raw_span=j.chosen_span,
        )
    return ExtractionDecision(
        action="take",
        reason="normalize_chosen_span",
        raw_span=j.chosen_span,
        normalized=normalize_usd_span(j.chosen_span),
    )
