"""Truth table: routing judgments -> call a handler or ask to clarify.

| known_function_fits | function / args                         | action        |
|---------------------|-----------------------------------------|---------------|
| < NOUL_NO           | (ignored)                               | clarify       |
| mid-band            | (ignored)                               | clarify       |
| >= NOUL_YES         | get_order + order_id                    | call          |
| >= NOUL_YES         | start_refund + order_id + refund_reason | call          |
| >= NOUL_YES         | cancel_order + order_id + cancel_scope  | call          |
| >= NOUL_YES         | required arg probability weak           | clarify       |
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from .questions import NOUL_NO, NOUL_YES

ActionKind = Literal["call", "clarify"]
MIN_ARG_PROBABILITY = 0.7


@dataclass(frozen=True)
class RoutingJudgments:
    known_function_fits: float
    function: str
    function_probability: float
    order_id: str
    order_id_probability: float
    refund_reason: str | None = None
    refund_reason_probability: float | None = None
    cancel_scope: str | None = None
    cancel_scope_probability: float | None = None


@dataclass(frozen=True)
class RoutingDecision:
    action: ActionKind
    reason: str
    function: str | None = None
    arguments: dict[str, Any] | None = None


def decide(j: RoutingJudgments) -> RoutingDecision:
    """Map Jev judgments to call-or-clarify. Code owns the decision."""
    if j.known_function_fits < NOUL_NO:
        return RoutingDecision(
            action="clarify",
            reason="no_known_function",
        )
    if j.known_function_fits < NOUL_YES:
        return RoutingDecision(
            action="clarify",
            reason="function_fit_unsettled",
        )
    if j.function_probability < MIN_ARG_PROBABILITY:
        return RoutingDecision(
            action="clarify",
            reason="function_choice_weak",
        )
    if j.order_id_probability < MIN_ARG_PROBABILITY:
        return RoutingDecision(
            action="clarify",
            reason="order_id_unclear",
        )

    if j.function == "get_order":
        return RoutingDecision(
            action="call",
            reason="route_get_order",
            function="get_order",
            arguments={"order_id": j.order_id},
        )

    if j.function == "start_refund":
        if (
            j.refund_reason is None
            or j.refund_reason_probability is None
            or j.refund_reason_probability < MIN_ARG_PROBABILITY
        ):
            return RoutingDecision(action="clarify", reason="refund_reason_unclear")
        return RoutingDecision(
            action="call",
            reason="route_start_refund",
            function="start_refund",
            arguments={"order_id": j.order_id, "reason": j.refund_reason},
        )

    if j.function == "cancel_order":
        if (
            j.cancel_scope is None
            or j.cancel_scope_probability is None
            or j.cancel_scope_probability < MIN_ARG_PROBABILITY
        ):
            return RoutingDecision(action="clarify", reason="cancel_scope_unclear")
        return RoutingDecision(
            action="call",
            reason="route_cancel_order",
            function="cancel_order",
            arguments={"order_id": j.order_id, "scope": j.cancel_scope},
        )

    return RoutingDecision(action="clarify", reason="unknown_function_label")
