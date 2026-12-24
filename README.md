# AI agent service starter

A small Python project for practising on [StartWarm](https://startwarm.dev). It is an assistant that answers questions about a made-up library catalogue, plus tests. You build your task on top of it.

It never calls a real AI model, so you need no API key and it costs nothing to run.

## Run it

You need Python 3.12.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.lock
uvicorn app:app --reload --host 127.0.0.1 --port 3001
```

Then ask it something:

```sh
curl -s http://127.0.0.1:3001/runs -H 'content-type: application/json' \
  -d '{"question": "Which book explains retries?"}'
```

The reply holds the answer, the books it relies on and a trace of every step.

## Test it

```sh
pytest -q
python evaluate.py
```

`evaluate.py` asks a fixed set of questions and prints a pass rate. One question fails on purpose: the search only matches exact words.

## Find your way around

| File | What it does |
| --- | --- |
| `model.py` | The model interface, and two stand-ins: `ScriptedModel` for tests and `OfflineModel` for running the app |
| `agent.py` | The loop that asks the model, runs tools and records the trace |
| `tools.py` | `search_books` and `get_book`, with checked arguments |
| `evaluate.py` | The evaluation runner. Its questions are in `eval_cases.json` |
| `app.py` | The web service |

It is deliberately simple. There is no fallback model, time limit, spending limit, permission check or saved history, and nothing checks that an answer matches its books.

## Hand in your task

StartWarm shows your ticket and the exact commands to begin. In short:

1. Fork this repository.
2. Create the `work/…` branch StartWarm gives you, and commit your work there.
3. Open a pull request into your own `tasks/…` branch, not `main`.
4. Paste the pull request link into StartWarm to get feedback.

Your fork, commits and pull request are public. GitHub can give you a [private email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) for commits.

Released under the MIT licence.
