# Active Directory Security Assessment, Hardening & Enumeration

**Aadith C H | Independent AWS lab + authorized TryHackMe exercise**

Two complementary projects: building and assessing an isolated AWS AD domain and reviewing privilege relationships in a separate training domain. Folder name `AD-Goat` is retained for compatibility only; neither report demonstrates completion of AD Goat.

## Highlights

| AWS assessment | TryHackMe enumeration |
|---|---|
| 3 Windows Server 2022 instances | 2,034 users, 59 groups |
| 26 findings (7 Medium, 11 Low, 8 Informational) | 27,368 relationships, 20,989 ACLs |
| Password policy, lockout event 4740, GPO, firewall and NLA evidence | Manual enumeration and BloodHound privilege exposure analysis |

## Documentation

- [Public technical report (PDF)](reports/AD-Security-Public-Report.pdf)
- [Detailed technical report](reports/Technical-Report.md)
- [Architecture](architecture/architecture.md)
- [Configuration inventory](configurations/README.md)
- [All 26 AWS findings and recommended actions](findings/aws-findings.md) ([CSV](findings/aws-findings.csv))
- [TryHackMe enumeration findings](findings/enumeration-findings.md)
- [Validation and limitations](evidence/validation.md)
- [SOC detection opportunities](evidence/soc-detection-opportunities.md)
- [Screenshot index](screenshots/EVIDENCE.md)

## Implementation evidence

### Password and lockout policies
![Password policy](screenshots/password-policy-after.png)
![Lockout policy](screenshots/lockout-policy.png)

### Controlled lockout result
![Lockout warning](screenshots/lockout-result.png)

### Firewall configuration
![Firewall profiles](screenshots/firewall-profiles.png)

## Skills demonstrated
AWS networking, Terraform, Active Directory, GPO, PowerShell, RSAT, identity security, BloodHound, risk assessment, evidence correlation and defensive recommendations.

## Scope
Configuration assessment and enumeration only. No successful exploitation or automated SOC deployment demonstrated in these two reports. Source screenshots and reported counts are point-in-time evidence; remediation closure is not established.
