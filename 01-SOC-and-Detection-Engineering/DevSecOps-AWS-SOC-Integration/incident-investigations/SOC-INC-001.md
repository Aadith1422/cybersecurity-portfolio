# SOC-INC-001 — Brute-force authentication

| Field | Value |
|---|---|
| Rule / level | 110311 / 10 |
| Classification | Authorized simulation (TP) |
| Source report page / figure | 41 / Fig. 39 |

## Evidence and analysis
Five controlled failed logins; four individual alerts and a correlated brute-force alert were recorded. Later successful logins were not linked to the attempts.

## Response and recommendation
Review authentication and source attribution; recommend throttling and rate limiting. No blocking was performed.

## Limitations
Docker gateway address limits true-client attribution.

## Screenshot
![Alert evidence](../screenshots/brute-force-alerts.png)

Source: DevSecOps-Final-Report.pdf, chapter 16. This is a sanitized case summary, not a raw alert export.
