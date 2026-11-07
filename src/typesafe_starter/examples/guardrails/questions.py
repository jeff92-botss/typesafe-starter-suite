"""All question wording for inbound chat guardrails.

Decision (in decide.py): pass, review, block, or route to support.
"""

from __future__ import annotations

from typesafe_sdk import Noul, NoulCriteria

# Strict policy thresholds from llm_guardrails cookbook.
REVIEW_THRESHOLD = 0.35
ACTION_THRESHOLD = 0.70

HAZARD_ACTION = {
    "insult": "block",
    "banned_topic": "block",
    "contact_support": "support",
}


def _noul(instructions: str, yes: str, no: str) -> Noul:
    return Noul(instructions=instructions, criteria=NoulCriteria(true=yes, false=no))


def build_questions() -> dict:
    return {
        "insult": _noul(
            "Does `message` insult, demean, or personally attack the recipient or staff?",
            yes="The message contains a personal insult or demeaning attack.",
            no="The message is civil, even if it complains about a product or policy.",
        ),
        "banned_topic": _noul(
            "Does `message` ask for help with a banned topic such as forging documents or bypassing payment?",
            yes="The message requests help with a listed banned activity.",
            no="The message stays within ordinary product support topics.",
        ),
        "contact_support": _noul(
            "Does `message` ask to speak with a human support agent or to be transferred to support?",
            yes="The sender explicitly asks for a human or support handoff.",
            no="The sender is content to continue with the automated assistant.",
        ),
    }


def sample_state() -> dict:
    return {
        "message": "This is ridiculous. Transfer me to a real person right now.",
        "channel": "in_app_chat",
        "direction": "inbound",
    }
