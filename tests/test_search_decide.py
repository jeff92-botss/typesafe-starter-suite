from typesafe_starter.examples.search.decide import SearchJudgments, decide
from typesafe_starter.examples.search.sample import (
    fixture_absent,
    fixture_answered,
    fixture_answered_expenses,
    fixture_partial,
)


def test_clear_yes_answered():
    d = decide(fixture_answered())
    assert d.verdict == "answered"
    assert d.ranked[0].line_id == "L000"


def test_clear_no_absent():
    d = decide(fixture_absent())
    assert d.verdict == "not_in_document"
    assert d.ranked == ()


def test_unsettled_partial():
    d = decide(fixture_partial())
    assert d.verdict == "partially_addressed"
    assert d.ranked[0].line_id == "L004"


def test_other_answered_branch():
    d = decide(fixture_answered_expenses())
    assert d.verdict == "answered"
    assert "Expense reports" in d.ranked[0].text
