"""Sample state + fixture answers for routing (no live API)."""

from __future__ import annotations

from .decide import RoutingDecision, RoutingJudgments, decide
from .questions import build_questions, sample_state


def fixture_refund_clear() -> RoutingJudgments:
    return RoutingJudgments(
        known_function_fits=0.94,
        function="start_refund",
        function_probability=0.91,
        order_id="ORD-1042",
        order_id_probability=0.88,
        refund_reason="damaged",
        refund_reason_probability=0.93,
    )


def fixture_no_fit() -> RoutingJudgments:
    return RoutingJudgments(
        known_function_fits=0.12,
        function="get_order",
        function_probability=0.40,
        order_id="ORD-1042",
        order_id_probability=0.35,
    )


def fixture_unsettled_fit() -> RoutingJudgments:
    return RoutingJudgments(
        known_function_fits=0.48,
        function="cancel_order",
        function_probability=0.55,
        order_id="ORD-1099",
        order_id_probability=0.60,
        cancel_scope="entire_order",
        cancel_scope_probability=0.50,
    )


def fixture_cancel_clear() -> RoutingJudgments:
    return RoutingJudgments(
        known_function_fits=0.90,
        function="cancel_order",
        function_probability=0.86,
        order_id="ORD-1099",
        order_id_probability=0.92,
        cancel_scope="entire_order",
        cancel_scope_probability=0.89,
    )


def run_fixtures() -> list[tuple[str, RoutingDecision]]:
    cases = [
        ("refund_clear", fixture_refund_clear()),
        ("no_fit", fixture_no_fit()),
        ("unsettled_fit", fixture_unsettled_fit()),
        ("cancel_clear", fixture_cancel_clear()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    state = sample_state()
    questions = build_questions([o["order_id"] for o in state["open_orders"]])
    print("state keys:", list(state))
    print("questions:", list(questions))
    for name, decision in run_fixtures():
        print(name, decision)
