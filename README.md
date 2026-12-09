# TypeSafe starter examples

Python cookbook examples for [TypeSafe](https://docs.typesafe.ai) System One.
Each example asks typed questions about a piece of state, then maps the
judgments to a decision in ordinary Python. The repo has eight families,
synthetic sample state, fixture answers, and unit tests. Tests and sample
runners use those fixtures, so the default path makes no API call.

![Terminal capture of an offline pytest run, then the routing example on fixture answers](docs/demo.gif)

The clip is a local run of `python -m pytest`, then
`python -m typesafe_starter.examples.routing.sample`.

## Examples

Each family is a directory under `src/typesafe_starter/examples/`.
`questions.py` holds the question wording, `decide.py` is the truth table,
and `sample.py` prints fixture decisions offline. The shared client helper
is `src/typesafe_starter/client.py`. Sample runners and tests stay on the
fixtures.

| Family | Example | What the decision code does |
| --- | --- | --- |
| Routing and function calling | [`routing`](src/typesafe_starter/examples/routing) | Map an order-support message to `get_order`, `start_refund`, or `cancel_order` with closed-set arguments, or ask for clarification. |
| Extraction | [`extraction`](src/typesafe_starter/examples/extraction) | Choose an amount span from regex candidates and normalize that span, or send a missing, unsettled, or invented span to review. |
| Search and matching | [`search`](src/typesafe_starter/examples/search) | Rank lines of a short policy note against a query, or report that the note does not answer it. |
| Scoring and features | [`scoring`](src/typesafe_starter/examples/scoring) | Score a vendor proposal on price fit, delivery speed, support quality, and contract clarity, then accept, review, or reject from a weighted composite the code owns. |
| Verification and escalation | [`verification`](src/typesafe_starter/examples/verification) | Judge whether a source supports, contradicts, or does not address a claim, then accept, reject, or escalate. |
| Classification | [`classification`](src/typesafe_starter/examples/classification) | Label a support ticket with a fine topic, fall back to the parent group, or send it to review. |
| Images | [`images`](src/typesafe_starter/examples/images) | Check a placeholder shelf photo for a package, locate it, and log the detection, skip the frame, or flag it unreadable. |
| Agent guardrails | [`guardrails`](src/typesafe_starter/examples/guardrails) | Screen an inbound chat message for an insult, a banned topic, and a request for a human, then pass, review, block, or route to support. |

## Run it

**Requirements.** Python 3.10 or newer. Install pins, from `pyproject.toml` and `requirements.txt`:

- `typesafe-sdk>=0.7.5,<0.8.0`
- `pillow>=10.0.0`
- `pytest>=8.0` for tests

**Install.** From the repo root:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
```

That editable install puts `typesafe_starter` on the module path.
`requirements.txt` lists the same libraries. The commands below import `typesafe_starter`, which the editable install
provides. If you install from the requirements file alone, prefix the
commands with `PYTHONPATH=src`.

**Tests.** Fixture decisions and SDK-object checks. They run without `TYPESAFE_API_KEY`.

```sh
python -m pytest
```

**An example.** Same offline path. `decide` runs on fixture answers.
Swap the family name for any directory in the table (`extraction`, `search`,
`scoring`, `verification`, `classification`, `images`, `guardrails`).

```sh
python -m typesafe_starter.examples.routing.sample
```

**Live calls.** Optional, and the only command here that contacts the API.
The client reads the key from `TYPESAFE_API_KEY`.
`TYPESAFE_BASE_URL` and `TYPESAFE_DEFAULT_MODEL` are optional overrides in
`client.py`. `.env.example` lists `TYPESAFE_API_KEY` empty. Copying that file
leaves the variable unset. Enter the key in the shell when you want a live run:

```bash
read -r -s -p 'TypeSafe API key: ' TYPESAFE_API_KEY
printf '\n'
export TYPESAFE_API_KEY
python scripts/live_probe_examples.py
```

The probe sends the synthetic sample state once per family and writes
`live_probe_results.json` in the repo root. Read that file before you publish
it. The shelf image checked in with the images example is a generated placeholder.

## Built with Grok Build

This suite was built and is maintained with Grok Build agents.

## Request syntax

Question objects, state, and the System One request are specified in the
TypeSafe docs: <https://docs.typesafe.ai>. Use the
[System One API](https://docs.typesafe.ai/api/system-one) and the
[Python SDK](https://docs.typesafe.ai/sdk/python) when you change a request.
The files here are the eight decision tables.

## License

MIT. See [LICENSE](LICENSE).
