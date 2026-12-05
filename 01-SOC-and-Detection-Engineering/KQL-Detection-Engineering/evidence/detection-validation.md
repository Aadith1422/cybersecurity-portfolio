# Detection validation

| Detection | MITRE ATT&CK | Severity | Logic | Result |
|---|---|---|---|---|
| Sensitive file reconnaissance | T1595.003 | Medium | AppRequests; 404; >=3 probes / 10 min | 6 windows; maximum 59 probes / 59 unique targets (source report) |
| LSASS credential dumping | T1003.001 | High | Sysmon ID 1; matching process and command-line indicators | 3 of 63 process events |
| Registry Run key persistence | T1547.001 | High | Sysmon ID 13; Run/RunOnce writes; suspicious path flag | 5 of 7 writes; 3 flagged, 2 legitimate, 2 excluded |
| Windows brute force | T1110 | High | SecurityEvent 4625; >=5 failures / 10 min / account, IP, host | 1 group; 6 failures |
| Password spraying | T1110.003 | High | SecurityEvent 4625; >=5 distinct users and attempts / 30 min / IP | 1 group; 8 attempts across 6 accounts |

## Independent offline review
- SysmonEvents.csv: 63 rows, 3 match the final process filter.
- SysmonRegistryEvents.csv: 7 rows, 5 match Run/RunOnce; 3 suspicious-path flags. Two matching legitimate entries remain visible, two unrelated writes excluded.
- WindowsSecurityEvents.csv: 18 rows. Fixed 10-minute bins yield one account/source/host group with 6 failures. Fixed 30-minute bins yield one source with 8 attempts and 6 distinct users. Benign cases remain below thresholds.
- The 88 records are simulated, not real incident evidence. No Azure KQL execution was performed during portfolio preparation.
- Web results (6 windows, maximum 59 probes and unique targets) are from the original documentation and count screenshot. Raw demo telemetry was not supplied.

## Screenshot provenance
See ../screenshots/EVIDENCE.md. Earlier registry and authentication screenshots do not establish final query execution.
