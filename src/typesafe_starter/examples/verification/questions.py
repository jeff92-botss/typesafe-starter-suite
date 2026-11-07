"""All question wording for citation / claim verification.

Decision (in decide.py): accept the claim, reject it, or escalate to a person.
"""

from __future__ import annotations

from typesafe_sdk import Choice

# Confidence gate from citation_check cookbook (not a Noul probability).
AUTO_ACCEPT_CONFIDENCE = 0.8

RELATION_CRITERIA = {
    "supports": "The source states the claim or directly implies that it is true.",
    "contradicts": "The source states the opposite of the claim or implies it is false.",
    "says_nothing": "The source does not address what the claim asserts, either way.",
}


def build_questions() -> dict:
    return {
        "relation": Choice(
            instructions="How does `source_excerpt` relate to `claim`?",
            criteria=RELATION_CRITERIA,
        ),
    }


def sample_state() -> dict:
    return {
        "claim": "Refunds are issued within five business days of approval.",
        "source_excerpt": (
            "Once a refund is approved, Finance posts it within five business days. "
            "Weekends and bank holidays do not count toward that window."
        ),
        "quote": "Finance posts it within five business days",
    }
