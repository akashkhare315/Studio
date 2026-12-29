# Runbook
## Deploy
git pull, then docker compose up -d --build --scale worker=10. Create a test job and confirm it is done.
## Rollback (not yet tested)
git log --oneline, git checkout GOOD_COMMIT, deploy again. The database is not rolled back.
## Incident response
1. Triage: alerts, dashboard, logs.
2. Contain: roll back or stop the API.
3. Preserve: save logs.
4. Remediate: fix, test, rotate exposed tokens.
5. Recover: test a job and check reserved credits.
6. Communicate: inform the team and users.