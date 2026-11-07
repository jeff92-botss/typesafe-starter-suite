"""Sample state + fixture answers for classification (no live API)."""

from __future__ import annotations

from .decide import ClassificationDecision, ClassificationJudgments, decide
from .questions import build_questions, sample_state


def fixture_fine() -> ClassificationJudgments:
    return ClassificationJudgments(topic="billing_refund", confidence=0.97)


def fixture_parent() -> ClassificationJudgments:
    return ClassificationJudgments(topic="shipping_delay", confidence=0.72)


def fixture_review() -> ClassificationJudgments:
    return ClassificationJudgments(topic="account_login", confidence=0.31)


def fixture_borderline_fine() -> ClassificationJudgments:
    return ClassificationJudgments(topic="billing_invoice", confidence=0.90)


def run_fixtures() -> list[tuple[str, ClassificationDecision]]:
    cases = [
        ("fine", fixture_fine()),
        ("parent", fixture_parent()),
        ("review", fixture_review()),
        ("borderline_fine", fixture_borderline_fine()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    print("ticket:", sample_state()["ticket"]["message"][:60], "...")
    print("questions:", list(build_questions()))
    for name, decision in run_fixtures():
        print(name, decision.level, decision.label)
