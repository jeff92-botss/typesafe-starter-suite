"""Truth table: Choice + confidence -> fine label / parent / review.

This family is the documented place to gate on confidence (not Noul probability).

| confidence              | action                         |
|-------------------------|--------------------------------|
| >= FINE_CONFIDENCE      | emit the fine topic label      |
| >= PARENT_CONFIDENCE    | emit the parent group instead  |
| < PARENT_CONFIDENCE     | send to review                 |
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .questions import FINE_CONFIDENCE, PARENT_CONFIDENCE, parent_of

Level = Literal["fine", "parent", "review"]


@dataclass(frozen=True)
class ClassificationJudgments:
    topic: str
    confidence: float


@dataclass(frozen=True)
class ClassificationDecision:
    level: Level
    label: str | None
    reason: str
    fine_topic: str
    confidence: float


def decide(j: ClassificationJudgments) -> ClassificationDecision:
    """Read Choice confidence to choose fine vs parent vs review."""
    if j.confidence >= FINE_CONFIDENCE:
        return ClassificationDecision(
            level="fine",
            label=j.topic,
            reason="high_confidence_fine",
            fine_topic=j.topic,
            confidence=j.confidence,
        )
    if j.confidence >= PARENT_CONFIDENCE:
        return ClassificationDecision(
            level="parent",
            label=parent_of(j.topic),
            reason="medium_confidence_parent",
            fine_topic=j.topic,
            confidence=j.confidence,
        )
    return ClassificationDecision(
        level="review",
        label=None,
        reason="low_confidence_review",
        fine_topic=j.topic,
        confidence=j.confidence,
    )
