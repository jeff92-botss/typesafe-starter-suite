# TypeSafe starter examples

Generic Python cookbook examples for routing, extraction, search, scoring,
verification, classification, images, and guardrails. Typed judgments are mapped
to decisions in Python. The examples include synthetic sample states, fixture
answers, and unit tests.

## Install

Requires Python 3.10 or newer.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
```

Alternatively, install the dependencies with `python -m pip install -r requirements.txt`.

## Configure live API access

Set `TYPESAFE_API_KEY` in your shell environment before making live calls. Enter
your own key locally; never commit it. `.env.example` documents the variable with
an empty value; copying that file does not load it into the environment.

For a shell prompt that avoids putting the value in command history (Bash):

```sh
read -r -s -p 'TypeSafe API key: ' TYPESAFE_API_KEY
printf '\n'
export TYPESAFE_API_KEY
```

## Run tests

```sh
python -m pytest
```

The default tests and sample runners use fixtures and do not make live API calls.
For example:

```sh
python -m typesafe_starter.examples.routing.sample
```

## Optional live probes

After setting the environment variable, run:

```sh
python scripts/live_probe_examples.py
```

This script makes live API calls using synthetic sample states and writes
`live_probe_results.json` locally. Review generated results before publishing
them. The included image asset is a placeholder, not a production evaluation.

## Layout

- `src/typesafe_starter/client.py`: shared client helper.
- `src/typesafe_starter/examples/`: question definitions, decisions, samples, and image asset.
- `tests/`: example decision tests and SDK-object smoke tests.
- `scripts/live_probe_examples.py`: optional live probes.
