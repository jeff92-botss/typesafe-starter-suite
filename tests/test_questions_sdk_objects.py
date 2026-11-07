"""Smoke-check that questions.py modules build real SDK objects (no network)."""

from typesafe_sdk import Box, Choice, Noul, Score

from typesafe_starter.examples.classification.questions import build_questions as class_q
from typesafe_starter.examples.extraction.questions import build_questions as extract_q
from typesafe_starter.examples.extraction.questions import sample_state as extract_state
from typesafe_starter.examples.guardrails.questions import build_questions as guard_q
from typesafe_starter.examples.images.questions import build_questions as image_q
from typesafe_starter.examples.routing.questions import build_questions as route_q
from typesafe_starter.examples.scoring.questions import build_questions as score_q
from typesafe_starter.examples.search.questions import build_questions as search_q
from typesafe_starter.examples.search.questions import sample_state as search_state
from typesafe_starter.examples.verification.questions import build_questions as verify_q


def test_routing_questions_are_sdk_objects():
    q = route_q(["ORD-1", "ORD-2"])
    assert isinstance(q["known_function_fits"], Noul)
    assert isinstance(q["function"], Choice)


def test_extraction_questions_are_sdk_objects():
    q = extract_q(extract_state()["candidates"])
    assert isinstance(q["total_present"], Noul)
    assert isinstance(q["total_span"], Choice)


def test_search_questions_are_sdk_objects():
    state = search_state()
    q = search_q(state["query"], state["lines"])
    assert isinstance(q["exists"], Noul)
    assert isinstance(q["where"], Choice)


def test_scoring_questions_are_sdk_objects():
    q = score_q()
    assert all(isinstance(v, Score) for v in q.values())


def test_verification_questions_are_sdk_objects():
    assert isinstance(verify_q()["relation"], Choice)


def test_classification_questions_are_sdk_objects():
    assert isinstance(class_q()["topic"], Choice)


def test_image_questions_are_sdk_objects():
    q = image_q()
    assert isinstance(q["package_present"], Noul)
    assert isinstance(q["package_box"], Box)
    assert isinstance(q["package_condition"], Choice)


def test_guardrail_questions_are_sdk_objects():
    q = guard_q()
    assert all(isinstance(v, Noul) for v in q.values())

