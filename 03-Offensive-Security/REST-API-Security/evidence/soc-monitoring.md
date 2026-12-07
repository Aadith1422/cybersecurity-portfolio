# SOC monitoring opportunities (proposed)

| Telemetry | Detection opportunity |
| --- | --- |
| API access logs | Repeated authorization denials or unusual access across object IDs. |
| Authentication logs | Repeated failures by account/source and abnormal successful sessions. |
| Gateway metrics | Quota breaches, abnormal request volume, latency and error spikes. |
| GraphQL metadata | Unexpected operation volume or complexity and denied sensitive fields. |
| Inventory / change logs | Unexpected route exposure or policy changes. |
| Application logs | Validation failures and unexpected server errors. |

Log request IDs, route templates, status, duration and pseudonymized principal identifiers. Do not log passwords, tokens, cookies or sensitive response bodies. These are recommendations, not validated rules.
