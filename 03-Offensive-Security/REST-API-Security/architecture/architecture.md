# Architecture and trust boundaries

## Reported local lab deployment
```mermaid
flowchart LR
 A[Authorized tester] --> B[Burp Suite / Postman / browser]
 B --> C[V-API local Docker]
 B --> D[crAPI local Docker]
```

PortSwigger GraphQL exercises and Petstore observations were separate from the Docker lab.

## Proposed gateway architecture (not deployed)
```mermaid
flowchart LR
 C[Client] --> G[API gateway: identity and quotas]
 G --> R[REST services: ownership checks]
 G --> Q[GraphQL: resolver authorization]
 G --> L[Sanitized audit telemetry]
 R --> L
 Q --> L
```
