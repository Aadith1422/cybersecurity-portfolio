# Configuration inventory

AWS report pp. 5–18: Terraform-managed VPC, public/private subnets, three Windows Server 2022 instances, domain and DNS, departmental OUs and groups, workstation hardening GPO. CLIENT01 is a member server acting as a workstation. No NAT gateway. Bastion access restricted to a single source address; route association needs verification.

| Policy | Recorded result |
|---|---|
| Password length | 14 (was 7) |
| Complexity / reversible encryption | Enabled / disabled |
| History / minimum / maximum age | 10 / 1 day / 60 days |
| Lockout | 5 attempts, 15-minute duration and reset |
| Firewall | All three profiles enabled; inbound block, outbound allow |
| RDP | NLA verified; remaining settings not read back |
| Defender | Running; signature age and explicit policy gap remain |
| PowerShell | Module, script-block and transcription configured; incomplete runtime evidence |
| Idle lock | 900 seconds configured; behavior not tested |

Original Terraform, GPO exports and Sysmon/event files were not provided. No executable infrastructure is included.
