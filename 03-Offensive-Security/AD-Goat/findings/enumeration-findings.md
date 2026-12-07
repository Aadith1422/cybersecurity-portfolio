# TryHackMe enumeration findings

Source: AD Enumeration Report pp. 8, 12–18. Separate authorized training environment. No source severity scoring; these are qualitative observations.

| Observation | Security significance | Proposed mitigation |
|---|---|---|
| Broad RDP access and a privileged session on lower-tier workstation | Potential cross-tier privilege exposure | Restrict remote access; enforce tier-based privileged logon restrictions |
| No minimum password length/history or lockout threshold reported | Weak authentication baseline | Establish appropriate password and lockout policies |
| Two direct groups expanded to five effective memberships | Indirect privilege can be overlooked | Review nested memberships and effective access |
| Privileged tier group nested into Domain Admins | Review whether effective membership matches intended design | Audit group membership and tier design; nesting alone is not proof of misconfiguration |
| GPO metadata and ACL relationships collected | Indirect control relationships require review | Review graph relationships and individual GPO permissions |

BloodHound mapped a potential path to a Tier 1 group. No local admin acquisition, credential recovery or actual escalation is evidenced. An observed privileged session does not prove that credentials were accessible. No training answers, user-specific path or collection archive redistributed.
