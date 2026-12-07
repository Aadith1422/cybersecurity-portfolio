# Validation and evidence scope

## AWS lab
- Source pp. 8–11: password policy before/after; lockout policy; controlled lockout, LockedOut=True and BadPwdCount=5, Security event 4740. Four 4625 records shown in source were from the prior day and must not be attributed to the test.
- Source pp. 12–19, 49–52: workstation GPO applied; firewall active-store verification; NLA verified; PowerShell and idle-lock evidence incomplete.
- Source pp. 20–27, 53–55: targeted privileged group, Kerberos, ACL and GPO permission checks. No unexpected replication principal reported; no effective-permissions analysis. AS-REP status and some domain/audit queries rely on project record, not screenshots.
- Source pp. 28–39: 26 findings; 7 Medium, 11 Low, 8 Informational; none High. Closure not demonstrated.
- Source p. 40: no BloodHound, offensive attack simulation or Wazuh integration in AWS lab.

## TryHackMe lab
- Source pp. 6–12: object and membership enumeration; weak password/lockout settings; GPO metadata collected, individual GPO settings not reviewed.
- Source pp. 14–15: graph dataset counts as reported; potential privilege relationship exposure mapped, not exploited.
- Source pp. 16–18: monitoring and mitigations proposed, not implemented.

No original telemetry exports or graph collection files supplied; no independent lab rerun. Screenshots are selected source crops, not recreated evidence.
