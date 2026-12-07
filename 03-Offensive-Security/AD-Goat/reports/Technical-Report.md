# Active Directory security assessment, hardening and enumeration

Prepared for Aadith C H's cybersecurity portfolio. Derived from two original reports; separate lab scopes.

## 1. AWS assessment
Assessment 3–5 November 2026; report 7 November 2026. Terraform and Windows Server 2022: bastion in public subnet, domain controller and domain member in private subnet. Domain services, DNS, departmental OUs, role groups and workstation GPO configured. Configuration review only, plus a controlled account-lockout functional test. No offensive exploitation or password cracking.

26 findings: 0 High, 7 Medium, 11 Low, 8 Informational. Evidence supports 14-character minimum password length, lockout after five failed attempts for 15 minutes, Event 4740, three firewall profiles enabled and NLA. Priority gaps: route association, stale signatures, standing administrative privileges, unused join account, audit coverage and absence of centralized monitoring. See [findings](../findings/aws-findings.md).

Targeted checks reported no SPN-bearing user accounts, unexpected replication principals or unconstrained delegation; AS-REP result rests on project record. These checks do not establish effective permissions or eliminate all Kerberos/AD risk.

## 2. TryHackMe enumeration
Authorized exercise using low-privilege credentials; MMC, net, RSAT/PowerShell, SharpHound and BloodHound/Neo4j. Graph inventory as reported: 2,034 users, 59 groups, 4 computers, 28 OUs, 5 GPOs, 27,368 relationships and 20,989 ACLs. A potential cross-tier privilege exposure was identified involving broad RDP access and a privileged session on a lower-tier workstation. No escalation or credential theft was demonstrated. Individual GPO settings were out of scope. See [enumeration findings](../findings/enumeration-findings.md).

## 3. Defensive roadmap
Prioritize delegated administration, LAPS, controlled update path, restricted remote access, audit GPO and centralized event forwarding. Review tiering and group nesting, collect fresh evidence, validate log coverage and tune proposed detections. These actions are recommendations, not completed fixes.

## 4. Limitations
AWS and TryHackMe results are not combined into a single lab. AD Goat completion is not evidenced. No full penetration test, raw logs, Terraform files, BloodHound dataset or remediation re-test supplied. See [validation](../evidence/validation.md) and [screenshot index](../screenshots/EVIDENCE.md).

## Sources
- AD-Lab-Security-Report-Readable.pdf (57 pages), 7 November 2026.
- AD_Enumeration_Report.pdf (18 pages), undated training report.
Original documents retained privately; public report is a new synthesis.
