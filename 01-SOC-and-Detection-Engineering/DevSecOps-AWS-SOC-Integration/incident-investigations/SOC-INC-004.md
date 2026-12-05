# SOC-INC-004 — Jenkins security gate failure

| Field | Value |
|---|---|
| Rule / level | 110400 / 8 |
| Classification | Genuine pipeline failures (TP) |
| Source report page / figure | 42 / Fig. 42 |

## Evidence and analysis
Build 56 failed SonarCloud duplication gate (6.06% versus 3%). Build 58 failed release selection; exact root cause unconfirmed.

## Response and recommendation
Refactored repeated event hooks into emitSocEvent; Build 57 passed. Build 59 succeeded after Build 58. No bypass.

## Limitations
These are pipeline failures, not confirmed attacks; Build 58 root cause unknown.

## Screenshot
![Alert evidence](../screenshots/jenkins-gate-failures.png)

Source: DevSecOps-Final-Report.pdf, chapter 16. This is a sanitized case summary, not a raw alert export.
