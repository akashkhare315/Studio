# AI Studio (step 1)
    cp .env.example .env        # change the values
    docker compose up --build
    curl -X POST localhost:8000/api/generate -H "Authorization: Bearer change-me-alice" -H "Idempotency-Key: 1"
    curl localhost:8000/api/jobs/JOB_ID -H "Authorization: Bearer change-me-alice"
Credits: reserved on request, charged only on success, released on final failure or after 2 hours.

## Documents
- [Architecture](docs/architecture.md)
- [Load test](docs/load-test.md)
- [Findings](docs/findings.md)
- [Incident report](docs/incident.md)
- [Runbook](docs/runbook.md)
- [Evidence](screenshots)

## Run with edge layer
docker compose up -d --build --scale worker=10 (edge: http://localhost:8080)
Set APP_DB_PASSWORD in .env before the first run.

## Run with edge layer
docker compose up -d --build --scale worker=10 (edge: http://localhost:8080)
Set APP_DB_PASSWORD in .env before the first run.

## Not completed
Web page, TLS, full WAF and bot challenge, admin role, database row level security, request ID linked to job ID. Rollback is not tested.

## Run with edge layer
docker compose up -d --build --scale worker=10 (edge: http://localhost:8080)
Set APP_DB_PASSWORD in .env before the first run.

## Not completed
Web page, TLS, full WAF and bot challenge, admin role, database row level security, request ID linked to job ID. Rollback is not tested.

## AI use
Claude (Anthropic) wrote the code, configuration and document drafts. I ran the stack, load test, security tests and scans on my laptop and collected the evidence.
