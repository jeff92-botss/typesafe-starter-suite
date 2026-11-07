"""Build a TypeSafe client from environment variables.

Never hardcode an API key. Do not treat a failed API call as an answer.
Default example runners and tests use fixture answers and must not call the API.
"""

from __future__ import annotations

import os
from typing import Any, Mapping

from typesafe_sdk import TypeSafeClient

# https://docs.typesafe.ai/sdk/python/api/constants.md
API_KEY_ENV = "TYPESAFE_API_KEY"
BASE_URL_ENV = "TYPESAFE_BASE_URL"
DEFAULT_MODEL_ENV = "TYPESAFE_DEFAULT_MODEL"

# Images and Box are dreamer-ready and require this header:
# https://docs.typesafe.ai/images.md
IMAGE_HEADERS = {"TypeSafe-Danger-Zone-Images": "true"}


def build_client(**overrides: Any) -> TypeSafeClient:
    """Construct ``TypeSafeClient`` from ``TYPESAFE_API_KEY`` (and optional env overrides).

    Raises ``TypeSafeError`` if the key is missing or invalid — construction fails
    before any request is sent.
    """
    kwargs: dict[str, Any] = {}
    if "api_key" in overrides:
        kwargs["api_key"] = overrides["api_key"]
    elif os.environ.get(API_KEY_ENV):
        kwargs["api_key"] = os.environ[API_KEY_ENV]
    if "base_url" in overrides:
        kwargs["base_url"] = overrides["base_url"]
    elif os.environ.get(BASE_URL_ENV):
        kwargs["base_url"] = os.environ[BASE_URL_ENV]
    if "model" in overrides:
        kwargs["model"] = overrides["model"]
    elif os.environ.get(DEFAULT_MODEL_ENV):
        kwargs["model"] = os.environ[DEFAULT_MODEL_ENV]
    for key in ("retry", "timeout", "headers", "compression"):
        if key in overrides:
            kwargs[key] = overrides[key]
    return TypeSafeClient(**kwargs)


def ask(
    state: Any,
    questions: Mapping[str, Any],
    *,
    client: TypeSafeClient | None = None,
    model: str | None = None,
    assets: Mapping[str, Any] | None = None,
    extra_headers: Mapping[str, str] | None = None,
) -> Any:
    """Call ``client.system_one``. Propagate API errors; never invent an answer.

    Do not use this from default sample runners or unit tests.
    """
    owns_client = client is None
    if client is None:
        client = build_client()
    try:
        return client.system_one(
            state=state,
            questions=questions,
            model=model,
            assets=assets,
            extra_headers=extra_headers,
        )
    finally:
        if owns_client:
            client.close()
