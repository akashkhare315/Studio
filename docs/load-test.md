# Load test report
**Environment:** Windows laptop, Docker Desktop, Compose v5.1.3, k6 (Docker image). Script: load.js
**Test:** 50 users, each creating 1 job at the same time.

## API result (first run, 1 worker)
50/50 accepted, 0% failed, 73 req/s, average 578 ms, p95 631 ms.

## What broke first
One worker could not keep up: 49 jobs queued, 1 running.
At 30-90 s per job, 50 jobs need about 50 minutes (estimate, not measured).
The 30-minute reconciler would also have failed jobs that were only waiting.

## Changes
Workers 1 -> 10 and reconciler limit 30 minutes -> 2 hours.

## After
All jobs done. Second run finished in about 11 minutes (approximate upper figure).

## Limitations
API response times were not recorded for the second run.
The first batch was not allowed to finish on 1 worker.
Later change: the reconciler now releases only jobs no longer active in the queue, so waiting jobs are not failed by age.

Run with: docker compose up -d --scale worker=10

