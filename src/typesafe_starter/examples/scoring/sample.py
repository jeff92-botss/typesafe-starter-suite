"""Sample state + fixture answers for scoring (no live API)."""

from __future__ import annotations

from .decide import ScoringDecision, ScoringJudgments, decide
from .questions import build_questions, sample_state


def fixture_accept() -> ScoringJudgments:
    return ScoringJudgments(
        price_fit=2.8,
        delivery_speed=2.6,
        support_quality=2.9,
        contract_clarity=2.7,
    )


def fixture_reject() -> ScoringJudgments:
    return ScoringJudgments(
        price_fit=0.4,
        delivery_speed=0.6,
        support_quality=0.5,
        contract_clarity=0.3,
    )


def fixture_review() -> ScoringJudgments:
    return ScoringJudgments(
        price_fit=1.6,
        delivery_speed=1.5,
        support_quality=1.7,
        contract_clarity=1.4,
    )


def fixture_price_drag() -> ScoringJudgments:
    # Strong ops, weak price — mid composite under default weights
    return ScoringJudgments(
        price_fit=0.5,
        delivery_speed=2.8,
        support_quality=2.7,
        contract_clarity=2.5,
    )


def run_fixtures() -> list[tuple[str, ScoringDecision]]:
    cases = [
        ("accept", fixture_accept()),
        ("reject", fixture_reject()),
        ("review", fixture_review()),
        ("price_drag", fixture_price_drag()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    print("state vendor:", sample_state()["proposal"]["vendor"])
    print("questions:", list(build_questions()))
    for name, decision in run_fixtures():
        print(name, decision.action, round(decision.composite, 3))
