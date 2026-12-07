# Windows Endpoint Telemetry & Adversary Emulation

**Aadith C H | SOC Analyst portfolio | 10 September 2026**

## Overview
Manual endpoint investigation of two authorized Atomic Red Team simulations on a Windows EC2 lab host. Raw Sysmon events and native PowerShell/Event Viewer were used without SIEM correlation or an EDR console.

| Metric | Result |
|---|---|
| Investigated simulations | 2 |
| Sysmon event types | 1, 11, 13 |
| ATT&CK mappings | 4 (2 primary, 2 supporting) |
| Original report figures | 10; 2 selected, masked extracts published |

## Investigation results
| Case | Evidence | Classification |
|---|---|---|
| [Registry persistence](incident-investigations/Registry-Persistence.md) | Process creation and registry value set; later cleanup | Confirmed authorized simulation |
| [LSASS memory](incident-investigations/LSASS-Credential-Dumping.md) | Suspicious process creation and dump-file creation | Confirmed authorized simulation; credential extraction not established |

## Architecture
```mermaid
flowchart TD
 A[Windows EC2 lab] --> B[Controlled Atomic Red Team activity]
 B --> C[Sysmon operational log]
 C --> D[Event 1 process creation]
 C --> E[Event 11 file creation]
 C --> F[Event 13 registry value set]
 D --> G[PowerShell and Event Viewer]
 E --> G
 F --> G
 G --> H[Manual correlation and SOC findings]
```

## Evidence
### Registry value set
![Masked Sysmon Event 13](screenshots/sysmon-registry-event-13.png)

### Dump-file creation
![Masked Sysmon Event 11](screenshots/sysmon-file-create-event-11.png)

## Documentation
- [Public portfolio report (PDF)](reports/Windows-Endpoint-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Architecture](architecture/architecture.md)
- [Telemetry configuration summary](configurations/README.md)
- [Evidence and timeline](evidence/detection-validation.md)
- [ATT&CK mapping](evidence/mitre-mapping.md)
- [Proposed defensive detection logic](detection-rules/README.md)
- [Read-only collection example](scripts/README.md)
- [Screenshot provenance](screenshots/EVIDENCE.md)

## Scope and limitations
The source report documents manual reconstruction, not deployed detection rules or measured detection performance. No raw EVTX, original Sysmon XML configuration or dump file was provided. Defender restoration was reported during cleanup, but no controlled enabled-versus-disabled prevention test or independent protection-state verification was supplied. Process and file records support correlation; independently verify matching ProcessGuid values against raw exports if available. No production compromise or credential extraction is claimed.

All testing was confined to an authorized lab. Public documentation excludes executable simulation instructions, raw dumps, host identifiers and unreviewed screenshots.
