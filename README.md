# AI Studio (step 1)
    cp .env.example .env        # change the values
    docker compose up --build
    curl -X POST localhost:8000/api/generate -H "Authorization: Bearer change-me-alice" -H "Idempotency-Key: 1"
    curl localhost:8000/api/jobs/JOB_ID -H "Authorization: Bearer change-me-alice"
Credits: reserved on request, charged only on success, released on final failure or after 30 minutes.
