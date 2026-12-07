# Additional API lab exercises

The source uses OWASP API Top 10 (2019). Its five exercises overlap with V-API VAPT and are not added to its six findings as unique vulnerabilities. The source mentions both crAPI and V-API, but individual crAPI vulnerability validation is not separately documented.

| Exercise | Source mapping | Evidence qualification |
| --- | --- | --- |
| BOLA | 2019 API1 | Cross-user access reported; overlaps API-01. |
| Broken authentication | 2019 API2 | Credential discovery reported in training lab. |
| Injection | 2019 API8 | HTTP 422 anomaly reported; insufficient alone to establish NoSQL injection. |
| Mass assignment | 2019 API6 | Acceptance of privileged property reported; effective privilege change not independently verified. |
| Improper assets management | 2019 API9 | Weak authentication in an exposed API version reported. |
