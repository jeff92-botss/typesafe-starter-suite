"""Sample state + fixture answers for images (no live API)."""

from __future__ import annotations

from .decide import BoxEdges, ImageDecision, ImageJudgments, decide
from .questions import ASSET_PATH, build_questions, sample_state_paths_only


def fixture_log() -> ImageJudgments:
    return ImageJudgments(
        package_present=0.93,
        box=BoxEdges(top=0.35, bottom=0.62, left=0.32, right=0.68),
        box_confidence=0.81,
        condition="intact",
        condition_probability=0.88,
    )


def fixture_skip() -> ImageJudgments:
    return ImageJudgments(
        package_present=0.11,
        box=BoxEdges(top=0.1, bottom=0.2, left=0.1, right=0.2),
        box_confidence=0.15,
        condition="intact",
        condition_probability=0.34,
    )


def fixture_unsettled() -> ImageJudgments:
    return ImageJudgments(
        package_present=0.48,
        box=BoxEdges(top=0.2, bottom=0.5, left=0.2, right=0.5),
        box_confidence=0.40,
    )


def fixture_low_box_conf() -> ImageJudgments:
    return ImageJudgments(
        package_present=0.85,
        box=BoxEdges(top=0.3, bottom=0.7, left=0.3, right=0.7),
        box_confidence=0.30,
        condition="damaged",
        condition_probability=0.55,
    )


def run_fixtures() -> list[tuple[str, ImageDecision]]:
    cases = [
        ("log", fixture_log()),
        ("skip", fixture_skip()),
        ("unsettled", fixture_unsettled()),
        ("low_box_conf", fixture_low_box_conf()),
    ]
    return [(name, decide(j)) for name, j in cases]


if __name__ == "__main__":
    print("asset exists:", ASSET_PATH.exists(), ASSET_PATH)
    print("state:", sample_state_paths_only())
    print("questions:", list(build_questions()))
    for name, decision in run_fixtures():
        print(name, decision.action, decision.reason)
