# API Gateway security design study

Six source notes cover gateway properties, advantages and challenges, protocol comparison, protocol selection, security configuration and threat mitigation. No deployable gateway configuration, runtime logs or validation were supplied.

## Proposed design controls

| Control | Design recommendation |
| --- | --- |
| Identity | Validate tokens, issuer, audience, expiry and scope; use appropriate OAuth/OIDC flows. |
| Authorization | Enforce route policies at gateway and object/field checks within services. |
| Resource protection | Use quotas, rate limits, request-size and GraphQL operation-cost budgets. |
| Transport | TLS; consider mTLS for service identity. |
| Validation | Schema and content-type enforcement; safe errors. |
| Observability | Request IDs, metrics, traces and sanitized audit logs. |
| Resilience | Load balancing, redundancy, timeout budgets and circuit breakers. |
| Replay protection | Short-lived tokens and appropriate replay controls for sensitive flows. |

## Trade-offs
Centralized routing and observability simplify client access, but gateways add latency, operational complexity and potential availability bottlenecks. REST, SOAP, RPC, gRPC and GraphQL were compared in the source; protocol choice depends on client needs and trust boundaries. No security protocol alone guarantees authorization.
