# serverless-webhook

A minimal HTTP-triggered webhook, deployed as a Python Google Cloud Function
(2nd gen). It currently just responds with a greeting and the current UTC
time — a starting point to build real webhook handling on top of.

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

Run the function locally:

```bash
functions-framework --target=hello_webhook --port=8080
```

Then in another terminal:

```bash
curl http://localhost:8080/
```

## Tests

```bash
pytest
```

## Deploy to Google Cloud (free tier)

Requires the [gcloud CLI](https://cloud.google.com/sdk/docs/install) and a
GCP project with the Cloud Functions and Cloud Build APIs enabled.

```bash
gcloud functions deploy hello-webhook \
  --gen2 \
  --runtime=python312 \
  --region=us-central1 \
  --source=. \
  --entry-point=hello_webhook \
  --trigger-http \
  --allow-unauthenticated
```

`gcloud` prints the function's HTTPS URL on success; `curl` it the same way
as the local server above. The Cloud Functions free tier covers 2 million
invocations per month, which is more than enough for development and light
production use.
