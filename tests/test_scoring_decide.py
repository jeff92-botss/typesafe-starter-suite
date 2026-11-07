from typesafe_starter.examples.scoring.decide import ScoringJudgments, decide
from typesafe_starter.examples.scoring.sample import (
    fixture_accept,
    fixture_price_drag,
    fixture_reject,
    fixture_review,
)


def test_clear_yes_accept():
    d = decide(fixture_accept())
    assert d.action == "accept"
    assert d.composite >= 0.70


def test_clear_no_reject():
    d = decide(fixture_reject())
    assert d.action == "reject"
    assert d.composite < 0.40


def test_mid_band_review():
    d = decide(fixture_review())
    assert d.action == "review"


def test_price_drag_review_or_reject():
    d = decide(fixture_price_drag())
    assert d.action in {"review", "reject"}
    # Under default weights, weak price pulls composite below accept.
    assert d.action != "accept"
