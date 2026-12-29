import random, time
from rq import get_current_job
from app.db import connect, finish

def generate(job_id):
    with connect() as c:
        row = c.execute("UPDATE jobs SET status='running' WHERE id=%s AND status IN ('queued','running') RETURNING id",
                        (job_id,)).fetchone()
    if not row:
        return  # already finished
    try:
        time.sleep(random.randint(30, 90))  # fake video generation
        if random.random() < 0.1:
            raise RuntimeError("simulated failure")
    except Exception:
        if not get_current_job().retries_left:
            finish(job_id, False)
        raise
    finish(job_id, True)
