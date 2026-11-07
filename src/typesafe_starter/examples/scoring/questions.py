"""All question wording for composite scoring of vendor proposals.

Decision (in decide.py): accept / review / reject from a weighted composite.
"""

from __future__ import annotations

from typesafe_sdk import Score

# Score levels are 0..3; normalize by dividing by 3 in decide.py.
MAX_LEVEL = 3

WEIGHTS = {
    "price_fit": 0.35,
    "delivery_speed": 0.25,
    "support_quality": 0.25,
    "contract_clarity": 0.15,
}

ACCEPT_AT = 0.70
REJECT_BELOW = 0.40


def build_questions() -> dict:
    return {
        "price_fit": Score(
            instructions="How well does `proposal.pricing` fit our budget for this work?",
            criteria=[
                "Far above budget; would need major cuts to consider.",
                "Somewhat expensive; workable only with concessions.",
                "Within budget with minor tradeoffs.",
                "Clearly within budget and competitively priced.",
            ],
        ),
        "delivery_speed": Score(
            instructions="How quickly can `proposal.timeline` deliver a usable result?",
            criteria=[
                "Timeline misses the launch window by weeks.",
                "Timeline is tight and leaves little buffer.",
                "Timeline meets the launch window with a modest buffer.",
                "Timeline finishes early with comfortable buffer.",
            ],
        ),
        "support_quality": Score(
            instructions="How strong is the ongoing support described in `proposal.support`?",
            criteria=[
                "No meaningful support after delivery.",
                "Email-only support with slow expected response.",
                "Named support contact with business-hours coverage.",
                "Dedicated support with clear SLAs and escalation path.",
            ],
        ),
        "contract_clarity": Score(
            instructions="How clear and complete are the terms in `proposal.contract_notes`?",
            criteria=[
                "Key terms are missing or contradictory.",
                "Several important terms are vague.",
                "Main terms are clear; a few minor gaps remain.",
                "Terms are specific, complete, and easy to act on.",
            ],
        ),
    }


def sample_state() -> dict:
    return {
        "proposal": {
            "vendor": "Northwind Logistics",
            "pricing": "Fixed $18,400 for the pilot, including two revision rounds.",
            "timeline": "Six weeks to first production cutover, one week of hypercare.",
            "support": "Named CSM, 8am–6pm local, 4-hour response SLA on Sev-1.",
            "contract_notes": "IP assignment, 30-day termination for convenience, liability capped at fees paid.",
        },
        "budget_ceiling_usd": 20000,
        "launch_deadline_weeks": 8,
    }
