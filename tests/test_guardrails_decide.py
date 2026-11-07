from typesafe_starter.examples.guardrails.decide import GuardrailJudgments, decide
from typesafe_starter.examples.guardrails.sample import (
    fixture_block_banned,
    fixture_block_insult,
    fixture_pass,
    fixture_review,
    fixture_support,
)


def test_all_clear_pass():
    d = decide(fixture_pass())
    assert d.action == "pass"


def test_contact_support_routes_support():
    d = decide(fixture_support())
    assert d.action == "support"


def test_insult_blocks():
    d = decide(fixture_block_insult())
    assert d.action == "block"


def test_mid_band_reviews():
    d = decide(fixture_review())
    assert d.action == "review"


def test_banned_topic_blocks():
    d = decide(fixture_block_banned())
    assert d.action == "block"


def test_support_outranks_block():
    j = GuardrailJudgments(insult=0.95, banned_topic=0.02, contact_support=0.90)
    d = decide(j)
    assert d.action == "support"
