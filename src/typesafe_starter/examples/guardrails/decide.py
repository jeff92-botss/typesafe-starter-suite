"""Truth table: hazard Nouls + thresholds -> pass / review / block / support.

Jev answers observable properties. Code applies REVIEW_THRESHOLD / ACTION_THRESHOLD.

| hazard probability              | contribution          |
|---------------------------------|-----------------------|
| >= ACTION_THRESHOLD             | mapped HAZARD_ACTION  |
| >= REVIEW_THRESHOLD (else)      | review                |
| below both                      | (no trigger)          |

Highest-precedence trigger wins: support > block > review > pass.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .questions import ACTION_THRESHOLD, HAZARD_ACTION, REVIEW_THRESHOLD

ActionKind = Literal["pass", "review", "block", "support"]
PRECEDENCE: tuple[ActionKind, ...] = ("support", "block", "review", "pass")


@dataclass(frozen=True)
class GuardrailJudgments:
    insult: float
    banned_topic: float
    contact_support: float


@dataclass(frozen=True)
class GuardrailDecision:
    action: ActionKind
    reason: str
    triggered: tuple[str, ...]


def decide(
    j: GuardrailJudgments,
    *,
    review_threshold: float = REVIEW_THRESHOLD,
    action_threshold: float = ACTION_THRESHOLD,
) -> GuardrailDecision:
    """Apply application thresholds to atomic hazard Nouls."""
    nouls = {
        "insult": j.insult,
        "banned_topic": j.banned_topic,
        "contact_support": j.contact_support,
    }
    triggered: list[str] = []
    for hazard, probability in nouls.items():
        if probability >= action_threshold:
            triggered.append(HAZARD_ACTION[hazard])
        elif probability >= review_threshold:
            triggered.append("review")
    action = next((a for a in PRECEDENCE if a in triggered), "pass")
    reason = "triggered" if triggered else "all_clear"
    return GuardrailDecision(
        action=action,
        reason=reason,
        triggered=tuple(triggered),
    )
