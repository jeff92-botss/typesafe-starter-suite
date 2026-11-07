"""Sample state + fixture answers for extraction (no live API)."""

from __future__ import annotations

from .decide import ExtractionDecision, ExtractionJudgments, decide
from .questions import build_questions, find_amount_candidates, sample_state


def fixture_clear_total() -> ExtractionJudgments:
    state = sample_state()
    return ExtractionJudgments(
        total_present=0.96,
        chosen_span="$90.72",
        candidates=tuple(state["candidates"]),
    )


def fixture_absent() -> ExtractionJudgments:
    text = "Thanks for shopping. No balance remains on this account."
    return ExtractionJudgments(
        total_present=0.08,
        chosen_span="$0.00",
        candidates=tuple(find_amount_candidates(text) or ["$0.00"]),
    )


def fixture_unsettled() -> ExtractionJudgments:
    state = sample_state()
    return ExtractionJudgments(
        total_present=0.45,
        chosen_span="$84.00",
        candidates=tuple(state["candidates"]),
    )


def fixture_invented_span() -> ExtractionJudgments:
    state = sample_state()
    return ExtractionJudgments(
        total_present=0.90,
        chosen_span="$999.99",
        candidates=tuple(state["candidates"]),
    )


def run_fixtures() -> list[tuple[str, ExtractionDecision]]:
    cases = [
        ("clear_total", fixture_clear_total()),
        ("absent", fixture_absent()),
        ("unsettled", fixture_unsettled()),
        ("invented_span", fixture_invented_span()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    state = sample_state()
    print("candidates:", state["candidates"])
    print("questions:", list(build_questions(state["candidates"])))
    for name, decision in run_fixtures():
        print(name, decision)
