"""Truth table: support relation + confidence -> accept / reject / escalate.

Judgment is "how does the source relate to the claim?", never "should we escalate?".

| relation       | confidence                 | action   |
|----------------|----------------------------|----------|
| supports       | >= AUTO_ACCEPT_CONFIDENCE  | accept   |
| contradicts    | >= AUTO_ACCEPT_CONFIDENCE  | reject   |
| says_nothing   | >= AUTO_ACCEPT_CONFIDENCE  | reject   |
| any            | < AUTO_ACCEPT_CONFIDENCE   | escalate |
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .questions import AUTO_ACCEPT_CONFIDENCE

ActionKind = Literal["accept", "reject", "escalate"]


@dataclass(frozen=True)
class VerificationJudgments:
    relation: str
    confidence: float


@dataclass(frozen=True)
class VerificationDecision:
    action: ActionKind
    reason: str
    relation: str
    confidence: float


def decide(j: VerificationJudgments) -> VerificationDecision:
    """Map Choice relation + confidence to accept / reject / escalate."""
    if j.confidence < AUTO_ACCEPT_CONFIDENCE:
        return VerificationDecision(
            action="escalate",
            reason="low_confidence",
            relation=j.relation,
            confidence=j.confidence,
        )
    if j.relation == "supports":
        return VerificationDecision(
            action="accept",
            reason="source_supports_claim",
            relation=j.relation,
            confidence=j.confidence,
        )
    if j.relation == "contradicts":
        return VerificationDecision(
            action="reject",
            reason="source_contradicts_claim",
            relation=j.relation,
            confidence=j.confidence,
        )
    if j.relation == "says_nothing":
        return VerificationDecision(
            action="reject",
            reason="source_silent_on_claim",
            relation=j.relation,
            confidence=j.confidence,
        )
    return VerificationDecision(
        action="escalate",
        reason="unknown_relation",
        relation=j.relation,
        confidence=j.confidence,
    )
