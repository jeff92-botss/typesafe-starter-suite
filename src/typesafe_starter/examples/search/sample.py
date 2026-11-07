"""Sample state + fixture answers for search (no live API)."""

from __future__ import annotations

from .decide import SearchDecision, SearchJudgments, decide
from .questions import SAMPLE_LINES, build_questions, sample_state


def fixture_answered() -> SearchJudgments:
    # Mass on L000 (remote days)
    rel = [0.90, 0.03, 0.03, 0.02, 0.02]
    return SearchJudgments(exists=0.95, relevance=tuple(rel), lines=tuple(SAMPLE_LINES))


def fixture_absent() -> SearchJudgments:
    rel = [0.10, 0.10, 0.55, 0.15, 0.10]
    return SearchJudgments(exists=0.12, relevance=tuple(rel), lines=tuple(SAMPLE_LINES))


def fixture_partial() -> SearchJudgments:
    rel = [0.05, 0.05, 0.05, 0.05, 0.80]
    return SearchJudgments(exists=0.48, relevance=tuple(rel), lines=tuple(SAMPLE_LINES))


def fixture_answered_expenses() -> SearchJudgments:
    rel = [0.05, 0.88, 0.03, 0.02, 0.02]
    return SearchJudgments(exists=0.92, relevance=tuple(rel), lines=tuple(SAMPLE_LINES))


def run_fixtures() -> list[tuple[str, SearchDecision]]:
    cases = [
        ("answered", fixture_answered()),
        ("absent", fixture_absent()),
        ("partial", fixture_partial()),
        ("answered_expenses", fixture_answered_expenses()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    state = sample_state()
    print("query:", state["query"])
    print("questions:", list(build_questions(state["query"], state["lines"])))
    for name, decision in run_fixtures():
        print(name, decision.verdict, [r.line_id for r in decision.ranked])
