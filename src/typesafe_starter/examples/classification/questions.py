"""All question wording for hierarchical support-topic classification.

Decision (in decide.py): emit a fine label, fall back to a parent, or send to review.
"""

from __future__ import annotations

from typesafe_sdk import Choice

# Confidence routing as in classification_using_confidence cookbook.
FINE_CONFIDENCE = 0.9
# Below this, even the parent is too shaky — send to review.
PARENT_CONFIDENCE = 0.5

# Fine labels -> parent group
TAXONOMY: dict[str, str] = {
    "billing_refund": "billing",
    "billing_invoice": "billing",
    "shipping_delay": "shipping",
    "shipping_address": "shipping",
    "account_login": "account",
    "account_password": "account",
}

FINE_CRITERIA = {
    "billing_refund": "Customer wants money back or a credit for a charge.",
    "billing_invoice": "Customer asks about an invoice, receipt, or charge explanation.",
    "shipping_delay": "Customer says a package is late or asks where a shipment is.",
    "shipping_address": "Customer needs to change or correct a delivery address.",
    "account_login": "Customer cannot sign in or reaches an access error.",
    "account_password": "Customer wants to reset or change a password.",
}


def parent_of(fine_label: str) -> str:
    return TAXONOMY[fine_label]


def build_questions() -> dict:
    return {
        "topic": Choice(
            instructions="Which support topic best matches `ticket.message`?",
            criteria=FINE_CRITERIA,
        ),
    }


def sample_state() -> dict:
    return {
        "ticket": {
            "id": "T-7781",
            "message": "I was charged twice for order ORD-1042 and need the extra charge refunded.",
        },
        "taxonomy_parents": sorted(set(TAXONOMY.values())),
    }
