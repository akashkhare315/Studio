import time
from app.db import connect, finish

while True:
    with connect() as c:
        stale = c.execute("SELECT id FROM jobs WHERE status IN ('queued','running') "
                          "AND created_at < now() - interval '30 minutes'").fetchall()
    for (job_id,) in stale:
        finish(job_id, False)  # release reserved credits
    time.sleep(60)
