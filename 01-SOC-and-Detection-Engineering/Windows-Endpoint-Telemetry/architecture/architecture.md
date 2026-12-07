# Lab architecture

Source: original report sections 1–3 and Appendix.

- One Windows EC2 lab host with Sysmon deployed; local administrator context for authorized tests.
- Atomic Red Team generated controlled endpoint activity.
- Sysmon Operational log supplied process creation (1), file creation (11), and registry value set (13).
- PowerShell Get-WinEvent and Event Viewer were used to filter and manually correlate events.
- No SIEM, EDR console, or third-party log aggregation was used in the investigation.

```mermaid
flowchart LR
 A[Controlled simulation] --> B[Windows endpoint]
 B --> C[Sysmon operational log]
 C --> D[Native event analysis]
 D --> E[Timeline and classification]
 E --> F[Detection and hardening recommendations]
```
