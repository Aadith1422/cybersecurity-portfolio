# SOC-INC-003 — Docker runtime command execution

| Field | Value |
|---|---|
| Rule / level | 110202 / 7 |
| Classification | Likely benign positive |
| Source report page / figure | 42 / Fig. 41 |

## Evidence and analysis
18 of 137 alerts reviewed: nine per application container; timing and image identities aligned with builds 55, 57 and 59.

## Response and recommendation
Correlate executions with approved build activity; investigate unexplained commands.

## Limitations
119 historical alerts not individually examined; raw command and operator identity absent.

## Screenshot
![Alert evidence](../screenshots/docker-runtime-alerts.png)

Source: DevSecOps-Final-Report.pdf, chapter 16. This is a sanitized case summary, not a raw alert export.
