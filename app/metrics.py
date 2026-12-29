import time, uuid
from fastapi import Response
from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
from rq import Worker
from app.db import connect
from app.log import log

REQS = Counter("http_requests", "API requests", ["path", "status"])
TIME = Histogram("http_request_seconds", "Response time", ["path"])
QUEUE = Gauge("studio_queue_length", "Waiting jobs")
WORKERS = Gauge("studio_workers", "Live workers")
JOBS = Gauge("studio_jobs", "Jobs by status", ["status"])

def setup(app, queue):
    REQS.labels("/api/generate", "202")  # start at zero

    @app.middleware("http")
    async def track(request, call_next):
        rid, start, status = str(uuid.uuid4()), time.time(), 500
        try:
            response = await call_next(request)
            status = response.status_code
            response.headers["X-Request-ID"] = rid
            return response
        finally:
            route = request.scope.get("route")
            path = route.path if route else "other"
            if path != "/metrics":
                REQS.labels(path, str(status)).inc()
                TIME.labels(path).observe(time.time() - start)
                log("request", request_id=rid, path=path, status=status)

    @app.get("/metrics")
    def metrics():
        QUEUE.set(len(queue))
        WORKERS.set(len(Worker.all(connection=queue.connection)))
        with connect() as c:
            counts = dict(c.execute("SELECT status, count(*) FROM jobs GROUP BY status").fetchall())
        for s in ("queued", "running", "done", "failed"):
            JOBS.labels(s).set(counts.get(s, 0))
        return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
