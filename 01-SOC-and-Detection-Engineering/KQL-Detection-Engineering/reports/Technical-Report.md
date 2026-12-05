# Technical report — KQL Detection Engineering Lab

Source: original repository ZIP, commit `18594152a4046dca17da76f1e8f5d6f8089ec084`.

## Objective and scope
Build, test and document defensive KQL detections with MITRE ATT&CK mapping, false-positive considerations and investigation guidance. The web query uses Microsoft demo logs. The Windows detections use simulated CSV records (63 process, 7 registry, 18 authentication).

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

## Detection results
| Detection | MITRE ATT&CK | Severity | Logic | Result |
|---|---|---|---|---|
| Sensitive file reconnaissance | T1595.003 | Medium | AppRequests; 404; >=3 probes / 10 min | 6 windows; maximum 59 probes / 59 unique targets (source report) |
| LSASS credential dumping | T1003.001 | High | Sysmon ID 1; matching process and command-line indicators | 3 of 63 process events |
| Registry Run key persistence | T1547.001 | High | Sysmon ID 13; Run/RunOnce writes; suspicious path flag | 5 of 7 writes; 3 flagged, 2 legitimate, 2 excluded |
| Windows brute force | T1110 | High | SecurityEvent 4625; >=5 failures / 10 min / account, IP, host | 1 group; 6 failures |
| Password spraying | T1110.003 | High | SecurityEvent 4625; >=5 distinct users and attempts / 30 min / IP | 1 group; 8 attempts across 6 accounts |

## Methodology
Identify behavior and required telemetry; write filters and aggregations; test expected events and benign records; review thresholds and false positives; map to ATT&CK; document investigation and response. Windows result counts were cross-checked offline using equivalent Python logic; the original KQL was not rerun in Azure.

## Investigation and response
Review relevant event fields, time, host, identity and source, correlate related events and verify authorization before escalating. Response guidance is documented in the original detection notes; no response actions were executed in this lab. Successful logon after failures merits investigation, not automatic proof of compromise.

## Limitations
- Demo and simulated telemetry only; no live Windows endpoint or continuously connected SIEM in this lab.
- Web reconnaissance is aggregated by fixed time window, not by source IP (demo ClientIP was 0.0.0.0). Demo data is not bundled.
- LSASS rule covers a specific process/command-line pattern; it does not verify the actual target process or a completed dump.
- Registry path flags are triage indicators, not proof of maliciousness; legitimate startup entries also match.
- Authentication rules use fixed windows and may miss slow or boundary-straddling attacks. Success correlation is not implemented.
- No automated alerts, tickets or endpoint response. Thresholds require production baselining.
- Earlier screenshots of registry and brute force use different query versions. Fresh KQL execution evidence for the final rules is still needed.

## Evidence
See [validation notes](../evidence/detection-validation.md) and [screenshot index](../screenshots/EVIDENCE.md).
