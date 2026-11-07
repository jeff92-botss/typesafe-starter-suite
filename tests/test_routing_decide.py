from typesafe_starter.examples.routing.decide import RoutingJudgments, decide
from typesafe_starter.examples.routing.sample import (
    fixture_cancel_clear,
    fixture_no_fit,
    fixture_refund_clear,
    fixture_unsettled_fit,
)


def test_clear_yes_calls_refund():
    d = decide(fixture_refund_clear())
    assert d.action == "call"
    assert d.function == "start_refund"
    assert d.arguments == {"order_id": "ORD-1042", "reason": "damaged"}


def test_clear_no_clarifies():
    d = decide(fixture_no_fit())
    assert d.action == "clarify"
    assert d.reason == "no_known_function"


def test_unsettled_mid_band_clarifies():
    d = decide(fixture_unsettled_fit())
    assert d.action == "clarify"
    assert d.reason == "function_fit_unsettled"


def test_cancel_clear_calls():
    d = decide(fixture_cancel_clear())
    assert d.action == "call"
    assert d.function == "cancel_order"
    assert d.arguments["scope"] == "entire_order"


def test_weak_refund_reason_clarifies():
    j = RoutingJudgments(
        known_function_fits=0.92,
        function="start_refund",
        function_probability=0.90,
        order_id="ORD-1042",
        order_id_probability=0.90,
        refund_reason="damaged",
        refund_reason_probability=0.40,
    )
    d = decide(j)
    assert d.action == "clarify"
    assert d.reason == "refund_reason_unclear"
