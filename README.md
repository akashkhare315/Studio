# AI Studio – DevOps & DevSecOps Assessment

A small AI video-generation platform built to demonstrate background job processing, reliable credit management, containerized deployment, monitoring and security practices.

The project uses fictional users and test data.

## 1. Getting Started

Clone the repository and create your environment file:

```bash
cp .env.example .env
```

Update the environment variables with your own values before starting the application.

Start the services:

```bash
docker compose up -d --build --scale worker=10
```

Once the containers are running, the services are available at:

| Service | URL |
|---|---|
| API | http://localhost:8000 |
| Health Check | http://localhost:8000/health |
| Nginx Edge | http://localhost:8080 |
| Grafana | http://localhost:3000 |
| Prometheus | http://localhost:9090 |

## 2. HTTPS Setup (Optional)

For local testing, you can generate a self-signed certificate:

```bash
docker run --rm -v "${PWD}/certs:/certs" alpine/openssl req -x509 -newkey rsa:2048 -nodes -days 30 -keyout /certs/key.pem -out /certs/cert.pem -subj "/CN=localhost"
```

Start the application with the TLS configuration:

```bash
docker compose -f docker-compose.yml -f docker-compose.tls.yml up -d --scale worker=10
```

Access the application at https://localhost:8443. The certificate is self-signed and intended for local testing only.

## 3. Running Tests

Run the automated API tests:

```bash
python -m unittest discover -s tests -v
```

The tests use the example tokens from `.env.example`.

GitHub Actions also runs the application tests and security checks when changes are pushed or a pull request is opened.

## 4. Credit Management

The application reserves credits when a generation request is accepted.

- Credits are charged only after successful processing.
- Reserved credits are released when a job finally fails.
- Idempotency keys prevent duplicate job submissions.
- The reconciler checks for jobs older than 5 minutes that are no longer active in the queue and releases their reserved credits.

## 5. Project Documentation

- [System Architecture](docs/architecture.md)
- [Load Test Results](docs/load-test.md)
- [Security Findings](docs/findings.md)
- [Incident Report](docs/incident.md)
- [Operational Runbook](docs/runbook.md)
- [Screenshots and Evidence](screenshots)

## 6. Current Limitations

- No web-based frontend.
- No trusted TLS certificate.
- No full WAF or bot-challenge implementation.
- No separate admin role.
- No database row-level security.
- Request IDs are not linked to job IDs.
- Backup and rollback procedures have not been tested.
- Lost-job recovery has not yet been verified by terminating a worker during processing.

These limitations are documented rather than presented as completed features.

## 7. Use of AI Tools

Claude (Anthropic) was used to write code, configuration and documentation drafts. I set up and ran the application locally, executed the tests and load tests, ran the security scans and collected the supporting evidence.
