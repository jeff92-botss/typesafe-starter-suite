"""Truth table: atomic scores -> weighted composite -> accept/review/reject.

Code owns WEIGHTS, ACCEPT_AT, REJECT_BELOW. Jev only scores each dimension.

| composite           | action  |
|---------------------|---------|
| >= ACCEPT_AT        | accept  |
| < REJECT_BELOW      | reject  |
| mid-band            | review  |
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .questions import ACCEPT_AT, MAX_LEVEL, REJECT_BELOW, WEIGHTS

ActionKind = Literal["accept", "review", "reject"]


@dataclass(frozen=True)
class ScoringJudgments:
    price_fit: float
    delivery_speed: float
    support_quality: float
    contract_clarity: float


@dataclass(frozen=True)
class ScoringDecision:
    action: ActionKind
    reason: str
    composite: float
    normalized: dict[str, float]


def composite_score(j: ScoringJudgments, weights: dict[str, float] = WEIGHTS) -> tuple[float, dict[str, float]]:
    raw = {
        "price_fit": j.price_fit,
        "delivery_speed": j.delivery_speed,
        "support_quality": j.support_quality,
        "contract_clarity": j.contract_clarity,
    }
    normalized = {k: v / MAX_LEVEL for k, v in raw.items()}
    total = sum(weights[k] * normalized[k] for k in weights)
    return total, normalized


def decide(j: ScoringJudgments, weights: dict[str, float] = WEIGHTS) -> ScoringDecision:
    """Combine atomic Score answers with application-owned weights."""
    total, normalized = composite_score(j, weights)
    if total >= ACCEPT_AT:
        return ScoringDecision(
            action="accept",
            reason="composite_accept",
            composite=total,
            normalized=normalized,
        )
    if total < REJECT_BELOW:
        return ScoringDecision(
            action="reject",
            reason="composite_reject",
            composite=total,
            normalized=normalized,
        )
    return ScoringDecision(
        action="review",
        reason="composite_mid_band",
        composite=total,
        normalized=normalized,
    )
