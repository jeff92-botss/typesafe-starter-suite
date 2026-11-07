from typesafe_starter.examples.classification.decide import ClassificationJudgments, decide
from typesafe_starter.examples.classification.sample import (
    fixture_borderline_fine,
    fixture_fine,
    fixture_parent,
    fixture_review,
)


def test_high_confidence_fine():
    d = decide(fixture_fine())
    assert d.level == "fine"
    assert d.label == "billing_refund"


def test_medium_confidence_parent():
    d = decide(fixture_parent())
    assert d.level == "parent"
    assert d.label == "shipping"


def test_low_confidence_review():
    d = decide(fixture_review())
    assert d.level == "review"
    assert d.label is None


def test_borderline_fine_threshold():
    d = decide(fixture_borderline_fine())
    assert d.level == "fine"
    assert d.label == "billing_invoice"
