# Logical lab architecture

Conceptual reconstruction from the original report; not a network inventory or a deployment specification.

```mermaid
flowchart TD
  G[Gitea source repositories] --> J[Jenkins controller]
  J --> A[Build agents]
  D[Dependency repositories] --> A
  S[Credential store] -. authorized use .-> J
  A --> L[LocalStack test infrastructure]
  J --> B[Build logs and results]
  C[CTFd scoreboard] -. challenge validation .-> B
```

Defensive trust boundaries: separate source authorship from trusted execution; isolate controller from build workloads; isolate dependency installation from sensitive stages; validate infrastructure before applying; authenticate approved agent hosts.
