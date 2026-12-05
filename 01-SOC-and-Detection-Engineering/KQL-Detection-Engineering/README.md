# KQL Detection Engineering Lab

**SOC detection engineering | Azure Data Explorer | MITRE ATT&CK**

[Original source repository](https://github.com/Aadith1422/kql-detection-engineering) · Source snapshot: `18594152a4046dca17da76f1e8f5d6f8089ec084` (6 October 2026).

## Overview

Developed four KQL detection files containing five queries, covering reconnaissance, credential access and persistence. Microsoft Log Analytics demo application logs support the web detection; simulated Windows telemetry is analyzed in the Azure Data Explorer SecurityLab database. The project is a defensive lab, not a production SIEM deployment.

## Highlights

| Metric | Result |
|---|---:|
| Detection files / queries | 4 / 5 |
| ATT&CK techniques and sub-techniques | 5 |
| Simulated CSV records | 88 |
| Telemetry source types | 3 |

## Architecture

```mermaid
flowchart TD
  A[Microsoft demo AppRequests] --> B[Log Analytics demo workspace]
  C[Simulated Sysmon CSVs] --> E[Azure Data Explorer - SecurityLab]
  D[Simulated Windows Security CSV] --> E
  B --> F[KQL detection queries]
  E --> F
  F --> G[Validate results and tune thresholds]
  G --> H[MITRE ATT&CK mapping]
  G --> I[SOC investigation and response guidance]
```

## Detection coverage and validation

| Detection | MITRE ATT&CK | Severity | Logic | Result |
|---|---|---|---|---|
| Sensitive file reconnaissance | T1595.003 | Medium | AppRequests; 404; >=3 probes / 10 min | 6 windows; maximum 59 probes / 59 unique targets (source report) |
| LSASS credential dumping | T1003.001 | High | Sysmon ID 1; matching process and command-line indicators | 3 of 63 process events |
| Registry Run key persistence | T1547.001 | High | Sysmon ID 13; Run/RunOnce writes; suspicious path flag | 5 of 7 writes; 3 flagged, 2 legitimate, 2 excluded |
| Windows brute force | T1110 | High | SecurityEvent 4625; >=5 failures / 10 min / account, IP, host | 1 group; 6 failures |
| Password spraying | T1110.003 | High | SecurityEvent 4625; >=5 distinct users and attempts / 30 min / IP | 1 group; 8 attempts across 6 accounts |

Windows counts independently cross-checked using Python equivalents of the supplied KQL filters and fixed-window aggregations; no fresh Azure execution was performed. Web results are source-documented only.

## Documentation and evidence

- [Public technical report (PDF)](reports/KQL-Detection-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Original detection rules](detection-rules/)
- [Original detection documentation](documentation/)
- [MITRE mapping](documentation/mitre-mapping.md)
- [Reproduction guide](configurations/README.md)
- [Validation and evidence provenance](evidence/detection-validation.md)
- [False-positive analysis](evidence/false-positive-analysis.md)
- [Simulated test datasets](test-data/)
- [Historical screenshot evidence](screenshots/EVIDENCE.md)

## Selected screenshot evidence

![Web reconnaissance count extract](screenshots/01-sensitive-file-reconnaissance.png)

![LSASS result extract](screenshots/02-lsass-credential-dumping.png)

Registry and authentication screenshots are retained as historical query evidence, not final-query validation.

## Limitations and next steps

- Demo and simulated telemetry only; no live Windows endpoint or continuously connected SIEM in this lab.
- Web reconnaissance is aggregated by fixed time window, not by source IP (demo ClientIP was 0.0.0.0). Demo data is not bundled.
- LSASS rule covers a specific process/command-line pattern; it does not verify the actual target process or a completed dump.
- Registry path flags are triage indicators, not proof of maliciousness; legitimate startup entries also match.
- Authentication rules use fixed windows and may miss slow or boundary-straddling attacks. Success correlation is not implemented.
- No automated alerts, tickets or endpoint response. Thresholds require production baselining.
- Earlier screenshots of registry and brute force use different query versions. Fresh KQL execution evidence for the final rules is still needed.

## Author

Aadith C H — SOC / detection engineering portfolio. This package reorganizes the original repository and adds a source-based summary and offline validation notes.
