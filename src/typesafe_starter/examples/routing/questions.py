"""All question wording for order-support tool routing.

Decision (in decide.py): which typed handler to call with which closed-set
arguments, or ask the user to clarify.
"""

from __future__ import annotations

from typesafe_sdk import Choice, Noul, NoulCriteria

# Default Noul band: https://docs.typesafe.ai/confidence.md
NOUL_YES = 0.7
NOUL_NO = 0.3

FUNCTIONS = {
    "get_order": "Look up the status or details of an existing order.",
    "start_refund": "Begin a refund for an order or line item.",
    "cancel_order": "Cancel an order that has not yet shipped.",
}

REFUND_REASONS = {
    "damaged": "The item arrived damaged or defective.",
    "wrong_item": "The customer received the wrong item.",
    "changed_mind": "The customer no longer wants the purchase.",
    "late_delivery": "The delivery arrived too late to be useful.",
}

CANCEL_SCOPES = {
    "entire_order": "Cancel every item on the order.",
    "single_item": "Cancel only one line item the customer names.",
}


def build_questions(order_ids: list[str]) -> dict:
    """Bundle companion Noul + function Choice + speculative closed-set args."""
    order_criteria = {oid: f"Order id {oid} from the customer's open orders." for oid in order_ids}
    return {
        "known_function_fits": Noul(
            instructions="Does `customer_message` ask the assistant to do one of the listed support actions?",
            criteria=NoulCriteria(
                true="The message clearly asks for order lookup, a refund, or a cancellation.",
                false="The message is a greeting, a policy question, or something outside order tools.",
            ),
        ),
        "function": Choice(
            instructions="Which support action does `customer_message` ask for?",
            criteria=FUNCTIONS,
        ),
        "order_id": Choice(
            instructions="Which order in `open_orders` is the customer referring to?",
            criteria=order_criteria,
        ),
        "refund_reason": Choice(
            instructions="What refund reason does `customer_message` give?",
            criteria=REFUND_REASONS,
        ),
        "cancel_scope": Choice(
            instructions="How much of the order should be cancelled?",
            criteria=CANCEL_SCOPES,
        ),
    }


def sample_state() -> dict:
    return {
        "customer_message": "Order ORD-1042 arrived smashed. Please refund it.",
        "open_orders": [
            {"order_id": "ORD-1042", "status": "delivered", "items": ["ceramic mug"]},
            {"order_id": "ORD-1099", "status": "processing", "items": ["tea towels"]},
        ],
        "available_actions": list(FUNCTIONS),
    }
