from typesafe_starter.examples.images.decide import BoxEdges, ImageJudgments, decide
from typesafe_starter.examples.images.questions import ASSET_PATH
from typesafe_starter.examples.images.sample import (
    fixture_log,
    fixture_low_box_conf,
    fixture_skip,
    fixture_unsettled,
)


def test_placeholder_png_exists():
    assert ASSET_PATH.is_file()


def test_clear_yes_logs():
    d = decide(fixture_log())
    assert d.action == "log_detection"
    assert d.condition == "intact"
    assert d.box is not None


def test_clear_no_skips():
    d = decide(fixture_skip())
    assert d.action == "skip"


def test_unsettled_flags():
    d = decide(fixture_unsettled())
    assert d.action == "flag_unreadable"
    assert d.reason == "presence_unsettled"


def test_low_box_confidence_flags():
    d = decide(fixture_low_box_conf())
    assert d.action == "flag_unreadable"
    assert d.reason == "box_low_confidence"
