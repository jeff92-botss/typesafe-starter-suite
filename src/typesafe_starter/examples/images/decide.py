"""Truth table: package Noul + Box (+ optional condition) -> log / skip / flag.

| package_present | box confidence        | action                                      |
|-----------------|-----------------------|---------------------------------------------|
| < NOUL_NO       | (ignored)             | skip                                        |
| mid-band        | (ignored)             | flag_unreadable                             |
| >= NOUL_YES     | >= MIN_BOX_CONFIDENCE | log_detection (include condition if strong) |
| >= NOUL_YES     | < MIN_BOX_CONFIDENCE  | flag_unreadable                             |
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .questions import MIN_BOX_CONFIDENCE, NOUL_NO, NOUL_YES

ActionKind = Literal["log_detection", "skip", "flag_unreadable"]
MIN_CONDITION_PROBABILITY = 0.7


@dataclass(frozen=True)
class BoxEdges:
    top: float
    bottom: float
    left: float
    right: float


@dataclass(frozen=True)
class ImageJudgments:
    package_present: float
    box: BoxEdges
    box_confidence: float
    condition: str | None = None
    condition_probability: float | None = None


@dataclass(frozen=True)
class ImageDecision:
    action: ActionKind
    reason: str
    box: BoxEdges | None = None
    condition: str | None = None


def decide(j: ImageJudgments) -> ImageDecision:
    """Map companion Noul + Box (+ optional Choice) to log / skip / flag."""
    if j.package_present < NOUL_NO:
        return ImageDecision(action="skip", reason="package_absent")
    if j.package_present < NOUL_YES:
        return ImageDecision(action="flag_unreadable", reason="presence_unsettled")
    if j.box_confidence < MIN_BOX_CONFIDENCE:
        return ImageDecision(
            action="flag_unreadable",
            reason="box_low_confidence",
            box=j.box,
        )
    condition = None
    if (
        j.condition is not None
        and j.condition_probability is not None
        and j.condition_probability >= MIN_CONDITION_PROBABILITY
    ):
        condition = j.condition
    return ImageDecision(
        action="log_detection",
        reason="package_located",
        box=j.box,
        condition=condition,
    )
