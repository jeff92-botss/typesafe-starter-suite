from typesafe_starter.examples.verification.decide import VerificationJudgments, decide
from typesafe_starter.examples.verification.sample import (
    fixture_accept,
    fixture_escalate,
    fixture_reject_contradicts,
    fixture_reject_silent,
)


def test_clear_supports_accept():
    d = decide(fixture_accept())
    assert d.action == "accept"


def test_clear_contradicts_reject():
    d = decide(fixture_reject_contradicts())
    assert d.action == "reject"
    assert d.reason == "source_contradicts_claim"


def test_silent_reject():
    d = decide(fixture_reject_silent())
    assert d.action == "reject"
    assert d.reason == "source_silent_on_claim"


def test_low_confidence_escalate():
    d = decide(fixture_escalate())
    assert d.action == "escalate"
