# Swagger Petstore demonstration API observations

Source: VAPT_Report.md, 27 March 2026. Historical source observations only; authorization scope, expected demo behavior and CVSS vectors were not supplied. No testing of this public service was performed during portfolio preparation.

| ID | Source finding | Source severity | Source CVSS | Evidence limitation |
| --- | --- | --- | --- | --- |
| PET-01 | Broken access control | Critical | 9.1 | Deletion success reported; intended authorization policy not established. |
| PET-02 | Missing rate limiting | High | 7.5 | 30 successful responses reported; does not establish unlimited throughput. |
| PET-03 | Broken authentication | High | 8.2 | Demo login response reported; no protected-session access verified. |
| PET-04 | Improper input validation | Medium | 6.5 | Input echoed by API; no backend injection execution proven. |
| PET-05 | IDOR pattern | Medium | 6.8 | Different public objects returned; private ownership policy not established. |

Do not present these as confirmed production vulnerabilities. Validate only against an authorized private replica with a defined access policy.
