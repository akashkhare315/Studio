# Findings register
Owner: intern.

| ID | Severity | Asset | Finding and impact | Evidence | Fix | Status and retest |
|---|---|---|---|---|---|---|
| F1 | Medium | API | No rate limit | 30 of 30 returned 200 | 20/min per user | Fixed: 20x200, 10x429 |
| F2 | High | Tokens | Placeholder tokens allow impersonation | .env.example | Strong tokens | Open |
| F3 | High | Database | App connects as database owner | docker-compose.yml | Least-privilege user | Fixed: runs as app, DELETE denied |
| F4 | Medium | API | Wrong tokens are not rate limited | Code review | Limit by IP | Fixed on edge port 8080: flood got 429 |
| F5 | Medium | API | /docs and /metrics public, no TLS | Code review | Restrict, add TLS | Partly fixed: edge hides docs and metrics; self-signed TLS on 8443, HTTP still open |
| F6 | Medium | Reliability | One worker, long queue | 49 queued | 10 workers | Fixed: all jobs done |
| F7 | Medium | Monitoring | Stopped worker still counted | Metric stayed 1 | Fixed count and TTL | Alert reached PENDING |

Dependency scan: no known vulnerabilities. Image scan: no fixable HIGH or CRITICAL findings; CI blocks on these. Unfixed ones only warn.




