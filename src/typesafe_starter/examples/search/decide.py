"""Truth table: search judgments -> ranked hits / partial / absent.

| exists            | action                                              |
|-------------------|-----------------------------------------------------|
| >= EXISTS_YES     | return lines ranked by Choice probability           |
| < EXISTS_NO       | report document has no answer (ignore top Choice)   |
| mid-band          | partially_addressed — return top lines for review   |
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from .questions import EXISTS_NO, EXISTS_YES, line_id

Verdict = Literal["answered", "partially_addressed", "not_in_document"]


@dataclass(frozen=True)
class SearchJudgments:
    exists: float
    # probability per line id, document order
    relevance: tuple[float, ...]
    lines: tuple[str, ...]


@dataclass(frozen=True)
class RankedLine:
    line_id: str
    text: str
    relevance: float


@dataclass(frozen=True)
class SearchDecision:
    verdict: Verdict
    reason: str
    ranked: tuple[RankedLine, ...]


def decide(j: SearchJudgments, *, top_k: int = 3) -> SearchDecision:
    """Map exists Noul + per-line Choice probs to a search verdict."""
    ranked_idx = sorted(range(len(j.lines)), key=lambda i: j.relevance[i], reverse=True)
    ranked = tuple(
        RankedLine(
            line_id=line_id(i),
            text=j.lines[i],
            relevance=j.relevance[i],
        )
        for i in ranked_idx[:top_k]
    )
    if j.exists >= EXISTS_YES:
        return SearchDecision(verdict="answered", reason="exists_yes", ranked=ranked)
    if j.exists < EXISTS_NO:
        return SearchDecision(
            verdict="not_in_document",
            reason="exists_no",
            ranked=(),
        )
    return SearchDecision(
        verdict="partially_addressed",
        reason="exists_unsettled",
        ranked=ranked,
    )
