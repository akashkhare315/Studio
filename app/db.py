import os, psycopg

COST = 10

def connect():
    return psycopg.connect(os.environ["DATABASE_URL"])

def finish(job_id, success):
    """Charge on success, release on failure. Safe to call twice."""
    with connect() as c:
        row = c.execute(
            "UPDATE jobs SET status=%s WHERE id=%s AND status IN ('queued','running') RETURNING user_id",
            ("done" if success else "failed", job_id)).fetchone()
        if row:
            c.execute("UPDATE users SET credits=credits-%s, reserved=reserved-%s WHERE id=%s",
                      (COST if success else 0, COST, row[0]))
