from decimal import Decimal

from typesafe_starter.examples.extraction.decide import ExtractionJudgments, decide
from typesafe_starter.examples.extraction.sample import (
    fixture_absent,
    fixture_clear_total,
    fixture_invented_span,
    fixture_unsettled,
)


def test_clear_yes_takes_and_normalizes():
    d = decide(fixture_clear_total())
    assert d.action == "take"
    assert d.raw_span == "$90.72"
    assert d.normalized == Decimal("90.72")


def test_clear_no_none_found():
    d = decide(fixture_absent())
    assert d.action == "none_found"


def test_unsettled_reviews():
    d = decide(fixture_unsettled())
    assert d.action == "review"
    assert d.reason == "presence_unsettled"


def test_invented_span_reviews():
    d = decide(fixture_invented_span())
    assert d.action == "review"
    assert d.reason == "span_not_in_candidates"
