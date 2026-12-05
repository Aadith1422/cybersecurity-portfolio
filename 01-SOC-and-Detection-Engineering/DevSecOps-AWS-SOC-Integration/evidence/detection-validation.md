# SOC evidence and validation

Source: report pp. 39–44.

| Case | Scenario | Rule / level | Classification |
|---|---|---|---|
| [SOC-INC-001](../incident-investigations/SOC-INC-001.md) | Brute-force authentication | 110311 / 10 | Authorized simulation (TP) |
| [SOC-INC-002](../incident-investigations/SOC-INC-002.md) | Unauthorized administrator access | 110305 / 10 | Authorized access-control test (TP) |
| [SOC-INC-003](../incident-investigations/SOC-INC-003.md) | Docker runtime command execution | 110202 / 7 | Likely benign positive |
| [SOC-INC-004](../incident-investigations/SOC-INC-004.md) | Jenkins security gate failure | 110400 / 8 | Genuine pipeline failures (TP) |
| [SOC-INC-005](../incident-investigations/SOC-INC-005.md) | Container vulnerability findings | 110403 / 7 | Reported exposure (TP) |
| [SOC-INC-006](../incident-investigations/SOC-INC-006.md) | File integrity modification | 550 / 553 / 554; 5–7 | Verified benign positive |

Two deployment-success alerts (110408) in the selected 24-hour view; two gate failure alerts (110400); 15 FIM events over the selected seven-day window. The six cases are documented with classification, investigation and limitations. See [evidence index](../screenshots/EVIDENCE.md).
