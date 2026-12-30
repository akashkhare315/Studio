import os, time
from redis import Redis
from rq.exceptions import NoSuchJobError
from rq.job import Job
from app.db import connect, finish
from app.log import log

ALIVE = {"queued", "started", "scheduled", "deferred"}
redis = Redis.from_url(os.environ["REDIS_URL"])

def is_lost(job_id):
    try:
        return Job.fetch(job_id, connection=redis).get_status() not in ALIVE
    except NoSuchJobError:
        return True

while True:
    try:
        with connect() as c:
            rows = c.execute("SELECT id FROM jobs WHERE status IN ('queued','running') "
                             "AND created_at < now() - interval '5 minutes'").fetchall()
        for (job_id,) in rows:
            if is_lost(str(job_id)):
                finish(job_id, False)
                log("job_reconciled", job_id=str(job_id))
    except Exception as e:
        log("reconcile_error", error=str(e))
    time.sleep(60)
