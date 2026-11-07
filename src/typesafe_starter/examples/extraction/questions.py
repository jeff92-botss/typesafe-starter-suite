"""All question wording for pre-parsed value extraction.

Decision (in decide.py): normalize the chosen span, report none found, or review.
"""

from __future__ import annotations

import re

from typesafe_sdk import Choice, Noul, NoulCriteria

NOUL_YES = 0.7
NOUL_NO = 0.3

# Recall-tuned: catch every plausible amount; Jev picks the role.
AMOUNT_RE = re.compile(r"[$€£]\s?\d[\d,]*(?:\.\d{2})?")


def find_amount_candidates(text: str) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for match in AMOUNT_RE.findall(text):
        span = match.strip()
        if span and span not in seen:
            seen.add(span)
            out.append(span)
    return out


def build_questions(candidates: list[str]) -> dict:
    """Companion Noul (value present) + Choice over regex spans."""
    return {
        "total_present": Noul(
            instructions="Does `invoice_text` state a total the customer must pay?",
            criteria=NoulCriteria(
                true="A total due, amount owed, or balance to pay is written in the text.",
                false="The text has no payable total (only subtotals, taxes, or credits).",
            ),
        ),
        "total_span": Choice(
            instructions="Which amount in `candidates` is the total the customer must pay?",
            criteria={span: f"The span `{span}` as it appears in the invoice." for span in candidates},
        ),
    }


def sample_state() -> dict:
    invoice_text = (
        "Invoice INV-441.\n"
        "Subtotal: $84.00\n"
        "Tax: $6.72\n"
        "Total due: $90.72\n"
        "Store credit applied earlier: $5.00"
    )
    candidates = find_amount_candidates(invoice_text)
    return {
        "invoice_text": invoice_text,
        "candidates": candidates,
        "requested_value": "total_due",
    }
