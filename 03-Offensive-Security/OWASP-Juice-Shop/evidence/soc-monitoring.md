# Proposed SOC monitoring

| Source | Detection opportunity | Context |
|---|---|---|
| Authentication logs | Repeated failures and unusual success after failures | Correlate identity, source and time; tune legitimate retry noise |
| Recovery logs | Unusual password reset volume | Monitor without logging recovery secrets |
| API audit logs | Cross-account access denials or unexpected administrative actions | Record subject, object, decision and request ID |
| WAF/application logs | Injection-related anomalies | Correlate with app outcomes; avoid sensitive body capture |
| Endpoint telemetry | Unexpected child processes of web service | Review parent, user and execution context |
| Web server logs | Unusual directory access and errors | Establish baseline and distinguish scanners |

These are recommendations only; no SIEM rules deployed or validated in these source exercises.
