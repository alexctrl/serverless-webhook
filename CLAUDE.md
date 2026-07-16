# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A single HTTP-triggered Google Cloud Function (2nd gen, Python), deployed on
GCP's free tier. `main.py` currently exposes one function, `hello_webhook`,
which responds to any request with a JSON greeting and the current UTC time.
It's a starting skeleton for a real webhook receiver.

## Commands

```bash
# Setup
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

# Run locally on http://localhost:8080
functions-framework --target=hello_webhook --port=8080

# Run tests (single test file, no suite to select yet)
pytest

# Deploy (see README.md for full gcloud invocation and required flags)
gcloud functions deploy hello-webhook --gen2 --runtime=python312 \
  --region=us-central1 --source=. --entry-point=hello_webhook \
  --trigger-http --allow-unauthenticated
```

## Architecture

- `main.py` — the function entry point. Handlers are plain functions decorated
  with `@functions_framework.http`, taking a Flask `Request` and returning
  anything Flask can convert to a response (dict, string, tuple). The
  `--entry-point` flag passed to `gcloud functions deploy` must match the
  decorated function name.
- `functions-framework` is what makes the function locally runnable and is
  also the runtime GCP uses in production — the same `main.py` runs unchanged
  in both environments.
- Tests use `functions_framework.create_app(target, source)` to build a Flask
  test client around the handler directly, rather than spinning up a real
  server — see `test_main.py` for the pattern to follow when adding new
  handlers.
- `requirements.txt` is the production dependency set deployed by
  `gcloud functions deploy`; `requirements-dev.txt` layers `pytest` on top for
  local development. Keep runtime deps in `requirements.txt` only — anything
  test-only belongs in `requirements-dev.txt`.
