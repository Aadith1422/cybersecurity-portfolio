# SOC-INC-002 — Unauthorized administrator access

| Field | Value |
|---|---|
| Rule / level | 110305 / 10 |
| Classification | Authorized access-control test (TP) |
| Source report page / figure | 41 / Fig. 40 |

## Evidence and analysis
Regular authenticated user attempted a restricted student-editing endpoint; admin_access_denied event recorded.

## Response and recommendation
Validate RBAC and review account activity; repeat authorization tests.

## Limitations
No successful privilege escalation established; HTTP 403 not independently captured.

## Screenshot
![Alert evidence](../screenshots/admin-access-denied.png)

Source: DevSecOps-Final-Report.pdf, chapter 16. This is a sanitized case summary, not a raw alert export.
