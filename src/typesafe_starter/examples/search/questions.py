"""All question wording for line-by-line semantic search.

Decision (in decide.py): return ranked matching lines, or report no answer.
"""

from __future__ import annotations

from typesafe_sdk import Choice, Noul, NoulCriteria

# Documented pattern thresholds from semantic_find cookbook.
EXISTS_YES = 0.7
EXISTS_NO = 0.35

SAMPLE_LINES = [
    "Employees may work remotely up to three days each week with manager approval.",
    "Expense reports under $75 do not need itemized receipts.",
    "Password resets must complete within 24 hours of the request.",
    "The office kitchen fridge is emptied every Friday at 5pm.",
    "Parental leave is twelve weeks paid for primary caregivers.",
]


def line_id(i: int) -> str:
    return f"L{i:03d}"


def tag_document(lines: list[str]) -> str:
    return "\n".join(f"{line_id(i)}| {line}" for i, line in enumerate(lines))


def build_questions(query: str, lines: list[str]) -> dict:
    return {
        "exists": Noul(
            instructions=f'Does any line of the document address or answer: "{query}"?',
            criteria=NoulCriteria(
                true="At least one line states or directly implies the answer.",
                false="No line of the document addresses this question.",
            ),
        ),
        "where": Choice(
            instructions=f'Which line of the document contains the answer to: "{query}"?',
            criteria={line_id(i): None for i in range(len(lines))},
        ),
    }


def sample_state(query: str = "How many remote days are allowed?") -> dict:
    lines = list(SAMPLE_LINES)
    return {
        "query": query,
        "lines": lines,
        "document": tag_document(lines),
    }
