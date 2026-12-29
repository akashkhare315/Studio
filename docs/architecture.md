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
Planned, not built: WAF, bot challenge, TLS.