"""Sample state + fixture answers for verification (no live API)."""

from __future__ import annotations

from .decide import VerificationDecision, VerificationJudgments, decide
from .questions import build_questions, sample_state


def fixture_accept() -> VerificationJudgments:
    return VerificationJudgments(relation="supports", confidence=0.94)


def fixture_reject_contradicts() -> VerificationJudgments:
    return VerificationJudgments(relation="contradicts", confidence=0.97)


def fixture_reject_silent() -> VerificationJudgments:
    return VerificationJudgments(relation="says_nothing", confidence=0.88)


def fixture_escalate() -> VerificationJudgments:
    return VerificationJudgments(relation="supports", confidence=0.52)


def run_fixtures() -> list[tuple[str, VerificationDecision]]:
    cases = [
        ("accept", fixture_accept()),
        ("reject_contradicts", fixture_reject_contradicts()),
        ("reject_silent", fixture_reject_silent()),
        ("escalate", fixture_escalate()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    print("claim:", sample_state()["claim"])
    print("questions:", list(build_questions()))
    for name, decision in run_fixtures():
        print(name, decision.action, decision.reason)
