# SOC monitoring opportunities (proposed)

| Windows event | Defensive use | Status |
|---|---|---|
| 4740 | Account lockout; correlate caller and account | Observed in AWS lab; alerting not deployed |
| 4625 / 4771 / 4776 | Failed authentication and credential validation | Proposed correlation; 4625 observed on prior day |
| 4624 / 4672 | Privileged logons and unexpected workstation sessions | Proposed |
| 4728 | Privileged group membership changes | Proposed |
| 4662 | Directory object access, including unexpected replication access | Proposed; audit policy and suitable SACL required |
| 4768 / 4769 | Kerberos ticket activity and encryption review | Proposed |
| 4688 / 4103 / 4104 | Process and PowerShell telemetry; unusual enumeration behavior | Proposed; partial PowerShell evidence |

Baseline normal administration before alerting. Correlate identity, host, timing and business role; a single directory query does not establish malicious behavior. Wazuh forwarding, rule tuning and alert validation are future work in this AWS lab.

Conceptual ATT&CK references for defensive coverage (not observed attacks): Account Discovery T1087, Permission Groups Discovery T1069, Remote Desktop Protocol T1021.001. No successful lateral movement is claimed.
