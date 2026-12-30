import os, uuid
from fastapi import FastAPI, Header, HTTPException
from redis import Redis
from rq import Queue, Retry
from app.db import COST, connect, finish
from app.tasks import generate
from app import metrics
from app.log import log

app = FastAPI()
queue = Queue(connection=Redis.from_url(os.environ["REDIS_URL"]))
metrics.setup(app, queue)
TOKENS = {os.environ["ALICE_TOKEN"]: "alice", os.environ["BOB_TOKEN"]: "bob"}

def user_from(auth):
    user = TOKENS.get(auth.removeprefix("Bearer "))
    if not user:
        raise HTTPException(401, "invalid token")
    key = f"rate:{user}"
    count = queue.connection.incr(key)
    if count == 1:
        queue.connection.expire(key, 60)
    if count > 20:
        raise HTTPException(429, "too many requests")
    return user

@app.post("/api/generate", status_code=202)
def create(authorization: str = Header(""), idempotency_key: str = Header(...)):
    user = user_from(authorization)
    job_id = str(uuid.uuid4())
    with connect() as c:
        new = c.execute("INSERT INTO jobs (id,user_id,idem_key) VALUES (%s,%s,%s) ON CONFLICT DO NOTHING RETURNING id",
                        (job_id, user, idempotency_key)).fetchone()
        if not new:  # repeated click: return the same job
            old = c.execute("SELECT id FROM jobs WHERE user_id=%s AND idem_key=%s", (user, idempotency_key)).fetchone()
            return {"job_id": str(old[0])}
        ok = c.execute("UPDATE users SET reserved=reserved+%s WHERE id=%s AND credits-reserved>=%s RETURNING id",
                       (COST, user, COST)).fetchone()
        if not ok:
            raise HTTPException(402, "not enough credits")  # rolls back the job too
    try:
        queue.enqueue(generate, job_id, job_id=job_id, retry=Retry(max=3, interval=[10, 30, 60]), job_timeout=180)
    except Exception:
        finish(job_id, False)
        raise HTTPException(503, "queue unavailable")
    log("job_queued", job_id=job_id, user=user)
    return {"job_id": job_id}

@app.get("/api/jobs/{job_id}")
def status(job_id: uuid.UUID, authorization: str = Header("")):
    user = user_from(authorization)
    with connect() as c:
        row = c.execute("SELECT status FROM jobs WHERE id=%s AND user_id=%s", (job_id, user)).fetchone()
    if not row:
        raise HTTPException(404, "not found")
    return {"job_id": str(job_id), "status": row[0]}


from app import health
health.setup(app, queue)

