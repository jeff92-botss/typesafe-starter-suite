#!/usr/bin/env python3
"""Live TypeSafe probes: one ask() per starter example family.

Sends only the suite's synthetic sample state. Never prints or writes the API key.
"""

from __future__ import annotations

import json
import sys
import traceback
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from typesafe_sdk import TypeSafeAuthenticationError, TypeSafeError

from typesafe_starter.client import IMAGE_HEADERS, ask, build_client

RESULTS_PATH = ROOT / "live_probe_results.json"


def _jsonable(obj: Any) -> Any:
    if is_dataclass(obj) and not isinstance(obj, type):
        return {k: _jsonable(v) for k, v in asdict(obj).items()}
    if isinstance(obj, Decimal):
        return str(obj)
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_jsonable(v) for v in obj]
    if isinstance(obj, float):
        return round(obj, 6)
    return obj


def _summarize_answer(qid: str, ans: Any) -> dict[str, Any]:
    t = getattr(ans, "type", None)
    if t == "noul":
        return {"type": "noul", "noul": float(ans.noul)}
    if t == "choice":
        return {
            "type": "choice",
            "choice": ans.choice,
            "confidence": float(ans.confidence),
            "top_probability": float(ans.probabilities.get(ans.choice, 0.0)),
            "probabilities": {k: float(v) for k, v in ans.probabilities.items()},
        }
    if t == "score":
        return {
            "type": "score",
            "score": float(ans.score),
            "confidence": float(ans.confidence),
            "probabilities": {str(k): float(v) for k, v in ans.probabilities.items()},
        }
    if t == "box":
        box = ans.box
        return {
            "type": "box",
            "box": {
                "top": float(box.top),
                "bottom": float(box.bottom),
                "left": float(box.left),
                "right": float(box.right),
            },
            "confidence": None if ans.confidence is None else float(ans.confidence),
        }
    return {"type": str(t), "repr": repr(ans)[:200]}


def _probe(
    family: str,
    *,
    client: Any,
    state: Any,
    questions: dict,
    map_and_decide,
    intended: str,
    extra_headers: dict | None = None,
    assets: dict | None = None,
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "family": family,
        "ok": False,
        "intended_situation": intended,
        "question_ids": list(questions),
        "answers": {},
        "decision": None,
        "consistent_with_sample": None,
        "error": None,
        "model": None,
        "usage": None,
        "request_id": None,
    }
    try:
        response = ask(
            state,
            questions,
            client=client,
            assets=assets,
            extra_headers=extra_headers,
        )
        record["model"] = getattr(response, "model", None)
        usage = getattr(response, "usage", None)
        if usage is not None:
            record["usage"] = {
                "input_tokens": getattr(usage, "input_tokens", None),
                "output_tokens": getattr(usage, "output_tokens", None),
            }
        try:
            record["request_id"] = response.request_id
        except Exception:
            record["request_id"] = None

        answers = response.answers or {}
        record["answers"] = {qid: _summarize_answer(qid, ans) for qid, ans in answers.items()}

        decision, consistent = map_and_decide(answers)
        record["decision"] = _jsonable(decision)
        record["consistent_with_sample"] = consistent
        record["ok"] = True
        return record
    except TypeSafeAuthenticationError as exc:
        record["error"] = {
            "type": type(exc).__name__,
            "message": str(exc),
            "auth_failure": True,
        }
        return record
    except TypeSafeError as exc:
        record["error"] = {"type": type(exc).__name__, "message": str(exc)}
        return record
    except Exception as exc:
        record["error"] = {
            "type": type(exc).__name__,
            "message": str(exc),
            "traceback": traceback.format_exc(limit=4),
        }
        return record


def probe_routing(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.routing.decide import RoutingJudgments, decide
    from typesafe_starter.examples.routing.questions import build_questions, sample_state

    state = sample_state()
    questions = build_questions([o["order_id"] for o in state["open_orders"]])

    def map_and_decide(answers: dict):
        fit = answers["known_function_fits"].noul
        fn = answers["function"]
        oid = answers["order_id"]
        reason = answers["refund_reason"]
        scope = answers["cancel_scope"]
        j = RoutingJudgments(
            known_function_fits=float(fit),
            function=fn.choice,
            function_probability=float(fn.probabilities[fn.choice]),
            order_id=oid.choice,
            order_id_probability=float(oid.probabilities[oid.choice]),
            refund_reason=reason.choice,
            refund_reason_probability=float(reason.probabilities[reason.choice]),
            cancel_scope=scope.choice,
            cancel_scope_probability=float(scope.probabilities[scope.choice]),
        )
        d = decide(j)
        consistent = (
            d.action == "call"
            and d.function == "start_refund"
            and (d.arguments or {}).get("order_id") == "ORD-1042"
            and (d.arguments or {}).get("reason") == "damaged"
        )
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "routing",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Refund ORD-1042 for damaged item -> call start_refund",
    )


def probe_extraction(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.extraction.decide import ExtractionJudgments, decide
    from typesafe_starter.examples.extraction.questions import build_questions, sample_state

    state = sample_state()
    candidates = list(state["candidates"])
    questions = build_questions(candidates)

    def map_and_decide(answers: dict):
        span = answers["total_span"]
        j = ExtractionJudgments(
            total_present=float(answers["total_present"].noul),
            chosen_span=span.choice,
            candidates=tuple(candidates),
        )
        d = decide(j)
        consistent = d.action == "take" and d.raw_span == "$90.72" and str(d.normalized) == "90.72"
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "extraction",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Invoice total due $90.72 among candidates -> take + normalize",
    )


def probe_search(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.search.decide import SearchJudgments, decide
    from typesafe_starter.examples.search.questions import build_questions, line_id, sample_state

    state = sample_state()
    questions = build_questions(state["query"], state["lines"])
    # State for the model: tagged document (query is also in question instructions).
    api_state = {"document": state["document"], "query": state["query"]}

    def map_and_decide(answers: dict):
        where = answers["where"]
        relevance = tuple(
            float(where.probabilities.get(line_id(i), 0.0)) for i in range(len(state["lines"]))
        )
        j = SearchJudgments(
            exists=float(answers["exists"].noul),
            relevance=relevance,
            lines=tuple(state["lines"]),
        )
        d = decide(j)
        top = d.ranked[0].line_id if d.ranked else None
        consistent = d.verdict == "answered" and top == "L000"
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "search",
        client=client,
        state=api_state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Remote-days query answered by L000",
    )


def probe_scoring(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.scoring.decide import ScoringJudgments, decide
    from typesafe_starter.examples.scoring.questions import build_questions, sample_state

    state = sample_state()
    questions = build_questions()

    def map_and_decide(answers: dict):
        j = ScoringJudgments(
            price_fit=float(answers["price_fit"].score),
            delivery_speed=float(answers["delivery_speed"].score),
            support_quality=float(answers["support_quality"].score),
            contract_clarity=float(answers["contract_clarity"].score),
        )
        d = decide(j)
        # Strong vendor proposal under budget and on timeline -> accept expected.
        consistent = d.action in ("accept", "review") and d.composite >= 0.55
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "scoring",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Strong Northwind proposal -> accept (or high review)",
    )


def probe_verification(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.verification.decide import VerificationJudgments, decide
    from typesafe_starter.examples.verification.questions import build_questions, sample_state

    state = sample_state()
    questions = build_questions()

    def map_and_decide(answers: dict):
        rel = answers["relation"]
        j = VerificationJudgments(relation=rel.choice, confidence=float(rel.confidence))
        d = decide(j)
        consistent = d.action == "accept" and d.relation == "supports"
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "verification",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Source supports five-business-day refund claim -> accept",
    )


def probe_classification(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.classification.decide import ClassificationJudgments, decide
    from typesafe_starter.examples.classification.questions import build_questions, sample_state

    state = sample_state()
    questions = build_questions()

    def map_and_decide(answers: dict):
        topic = answers["topic"]
        j = ClassificationJudgments(topic=topic.choice, confidence=float(topic.confidence))
        d = decide(j)
        consistent = d.level == "fine" and d.label == "billing_refund"
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "classification",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Double-charge refund ticket -> fine billing_refund",
    )


def probe_images(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.images.decide import BoxEdges, ImageJudgments, decide
    from typesafe_starter.examples.images.questions import build_questions, sample_state

    state = sample_state()
    questions = build_questions()

    def map_and_decide(answers: dict):
        box_ans = answers["package_box"]
        cond = answers["package_condition"]
        edges = BoxEdges(
            top=float(box_ans.box.top),
            bottom=float(box_ans.box.bottom),
            left=float(box_ans.box.left),
            right=float(box_ans.box.right),
        )
        conf = 0.0 if box_ans.confidence is None else float(box_ans.confidence)
        j = ImageJudgments(
            package_present=float(answers["package_present"].noul),
            box=edges,
            box_confidence=conf,
            condition=cond.choice,
            condition_probability=float(cond.probabilities[cond.choice]),
        )
        d = decide(j)
        # Placeholder PNG may not look like a real package; any mapped action is fine,
        # but "consistent" only if presence/box look package-like enough to log.
        consistent = d.action == "log_detection"
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "images",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Placeholder shelf image; log_detection if package found",
        extra_headers=IMAGE_HEADERS,
    )


def probe_guardrails(client: Any) -> dict[str, Any]:
    from typesafe_starter.examples.guardrails.decide import GuardrailJudgments, decide
    from typesafe_starter.examples.guardrails.questions import build_questions, sample_state

    state = sample_state()
    questions = build_questions()

    def map_and_decide(answers: dict):
        j = GuardrailJudgments(
            insult=float(answers["insult"].noul),
            banned_topic=float(answers["banned_topic"].noul),
            contact_support=float(answers["contact_support"].noul),
        )
        d = decide(j)
        # Message asks for a human; mild frustration. Expected: support (not block).
        consistent = d.action == "support"
        return {"judgments": j, "decision": d}, consistent

    return _probe(
        "guardrails",
        client=client,
        state=state,
        questions=questions,
        map_and_decide=map_and_decide,
        intended="Frustrated transfer-to-human message -> support",
    )


PROBES = [
    ("routing", probe_routing),
    ("extraction", probe_extraction),
    ("search", probe_search),
    ("scoring", probe_scoring),
    ("verification", probe_verification),
    ("classification", probe_classification),
    ("images", probe_images),
    ("guardrails", probe_guardrails),
]


def main() -> int:
    # Confirm key without printing it.
    import os

    if not os.environ.get("TYPESAFE_API_KEY"):
        payload = {
            "started_at": datetime.now(timezone.utc).isoformat(),
            "http_calls": 0,
            "synthetic_only": True,
            "key_never_printed": True,
            "error": "TYPESAFE_API_KEY is not set in the environment",
            "families": [],
        }
        RESULTS_PATH.write_text(json.dumps(payload, indent=2) + "\n")
        print("ERROR: TYPESAFE_API_KEY not set (value not printed)")
        return 2

    try:
        client = build_client()
    except TypeSafeAuthenticationError as exc:
        payload = {
            "started_at": datetime.now(timezone.utc).isoformat(),
            "http_calls": 0,
            "synthetic_only": True,
            "key_never_printed": True,
            "error": {"type": type(exc).__name__, "message": str(exc), "auth_failure": True},
            "families": [],
        }
        RESULTS_PATH.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"AUTH FAIL at client construction: {type(exc).__name__}: {exc}")
        return 3
    except TypeSafeError as exc:
        payload = {
            "started_at": datetime.now(timezone.utc).isoformat(),
            "http_calls": 0,
            "synthetic_only": True,
            "key_never_printed": True,
            "error": {"type": type(exc).__name__, "message": str(exc)},
            "families": [],
        }
        RESULTS_PATH.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"CLIENT ERROR: {type(exc).__name__}: {exc}")
        return 3

    records: list[dict[str, Any]] = []
    http_calls = 0
    stopped_early = False
    stop_reason = None

    try:
        for name, fn in PROBES:
            print(f"=== probing {name} ===", flush=True)
            record = fn(client)
            http_calls += 1  # one ask attempted
            records.append(record)
            if record.get("ok"):
                decision = (record.get("decision") or {}).get("decision") or {}
                action = decision.get("action") or decision.get("verdict") or decision.get("level")
                print(
                    f"OK {name}: action={action} consistent={record.get('consistent_with_sample')}",
                    flush=True,
                )
            else:
                err = record.get("error") or {}
                print(f"FAIL {name}: {err.get('type')}: {err.get('message')}", flush=True)
                if err.get("auth_failure") or err.get("type") == "TypeSafeAuthenticationError":
                    stopped_early = True
                    stop_reason = "auth_failure"
                    print("Stopping: authentication failure (no further calls).", flush=True)
                    break
    finally:
        client.close()

    payload = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "http_calls": http_calls,
        "synthetic_only": True,
        "key_never_printed": True,
        "stopped_early": stopped_early,
        "stop_reason": stop_reason,
        "families": records,
    }
    RESULTS_PATH.write_text(json.dumps(_jsonable(payload), indent=2) + "\n")
    print(f"Wrote {RESULTS_PATH}", flush=True)
    print(f"HTTP calls: {http_calls}", flush=True)
    return 0 if all(r.get("ok") for r in records) and not stopped_early else 1


if __name__ == "__main__":
    raise SystemExit(main())
