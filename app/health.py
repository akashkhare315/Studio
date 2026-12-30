from fastapi import HTTPException
from app.db import connect

def setup(app, queue):
    @app.get("/health")
    def health():
        try:
            queue.connection.ping()
            with connect() as c:
                c.execute("SELECT 1")
        except Exception:
            raise HTTPException(503, "unhealthy")
        return {"status": "ok"}
