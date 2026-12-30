# Architecture and trust boundaries
```mermaid
flowchart LR
  U[Untrusted user or AI agent] --> A[API: auth, owner check, rate limit]
  subgraph Private Docker network
    R[(Redis)] --> W[Workers]
    W --> D[(PostgreSQL)]
  end
  A --> R
  A --> D
  P[Prometheus] --> A
  G[Grafana] --> P
```
Nginx edge on port 8080 limits requests per IP, blocks some bot names and hides docs and metrics. A faked browser name bypasses the bot rule. Port 8000 is open on the laptop only. Optional self-signed TLS on port 8443; HTTP ports remain open locally. No full WAF or bot challenge.

