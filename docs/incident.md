# Blameless postmortem (fictional incident)
## Summary
A manual Friday frontend deployment called http://localhost:8000/api in production. Every Generate Video click failed while sign-ups continued, and credits were still deducted.
## Impact
312 failed generations, about 10:20 to 14:10 IST. Credits not yet refunded. Loss of user trust and extra support work.
## Timeline (IST)
| Time | Event |
|---|---|
| 10:05 | Frontend deployed manually |
| 10:20 | Generate fails; credits deducted |
| 12:40 | First complaint on WhatsApp |
| 13:30 | Localhost API URL found |
| 14:10 | Old version restored manually |
## Root cause
The production build held a development API URL. The process allowed it: no URL validation, no post-deploy test, manual deployment. Credit deduction also did not seem to depend on job success; logs must confirm this.
## Detection gap
Nothing tested the real user journey. A customer reported it 2 h 20 min after failures began.
## What went well
The old version was still available to restore.
## Corrective actions
| Priority | Action | Owner |
|---|---|---|
| P0 | Identify and refund affected users | Backend lead |
| P0 | Charge only after a job succeeds | Backend lead |
| P1 | Fail the build if the bundle contains localhost | Frontend lead |
| P1 | Automated deploy, Generate smoke test, rollback | DevOps |
| P1 | Synthetic frontend check with 5 minute alert | DevOps |
| P2 | No Friday release without on-call owner | Engineering manager |
## Refund plan
1. Take all deductions from 10:05 to 14:10.
2. Match each to a successful video; unmatched ones are affected.
3. Back up, then refund once per deduction ID so reruns cannot double refund.
4. Compare with the 312 failures, then inform users.
## Prevention
The build check stops this exact error; the smoke test finds it in minutes. The NoGenerateRequests alert shows requests stopped arriving, but also fires when idle.
