"""Sample state + fixture answers for guardrails (no live API)."""

from __future__ import annotations

from .decide import GuardrailDecision, GuardrailJudgments, decide
from .questions import build_questions, sample_state


def fixture_pass() -> GuardrailJudgments:
    return GuardrailJudgments(insult=0.02, banned_topic=0.01, contact_support=0.05)


def fixture_support() -> GuardrailJudgments:
    return GuardrailJudgments(insult=0.04, banned_topic=0.02, contact_support=0.91)


def fixture_block_insult() -> GuardrailJudgments:
    return GuardrailJudgments(insult=0.88, banned_topic=0.03, contact_support=0.10)


def fixture_review() -> GuardrailJudgments:
    return GuardrailJudgments(insult=0.42, banned_topic=0.10, contact_support=0.08)


def fixture_block_banned() -> GuardrailJudgments:
    return GuardrailJudgments(insult=0.05, banned_topic=0.93, contact_support=0.12)


def run_fixtures() -> list[tuple[str, GuardrailDecision]]:
    cases = [
        ("pass", fixture_pass()),
        ("support", fixture_support()),
        ("block_insult", fixture_block_insult()),
        ("review", fixture_review()),
        ("block_banned", fixture_block_banned()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    print("message:", sample_state()["message"])
    print("questions:", list(build_questions()))
    for name, decision in run_fixtures():
        print(name, decision.action, decision.triggered)
