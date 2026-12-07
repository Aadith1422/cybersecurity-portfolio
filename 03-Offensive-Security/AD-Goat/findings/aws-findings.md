# AWS assessment findings

Source: AWS report pp. 28–39. Ratings are source ratings, not CVSS scores. Some items are evidence gaps or informational observations rather than demonstrated vulnerabilities. Remediation is proposed unless separately evidenced.

| ID | Severity | Area | Finding | Recommended action |
|---|---|---|---|---|
| F-01 | Medium | Infrastructure | Public subnet route-table association unconfirmed | Verify public and private route associations; capture both tables. |
| F-02 | Low | Infrastructure | Public RDP on bastion | Prefer managed access without public inbound RDP; retain narrow source restriction until migrated. |
| F-03 | Low | Infrastructure | Flow logs, EBS encryption and IMDSv2 evidence incomplete | Capture actual volume encryption, metadata settings and flow-log configuration. |
| F-04 | Informational | Infrastructure | Unused default VPC | Confirm no dependencies; remove or document accepted risk. |
| F-05 | Medium | Endpoint | Defender signatures eight days old | Refresh signatures and establish an approved update path. |
| F-06 | Low | Identity | Built-in Administrator holds standing top-level roles | Minimize standing membership; reserve recovery identity for break-glass use. |
| F-07 | Medium | Identity | Named admin still has standing Domain Admin rights | Delegate role-specific permissions and restrict privileged logons. |
| F-08 | Medium | Identity | Routine built-in Administrator use; LAPS not evidenced | Use named admin accounts and deploy Windows LAPS. |
| F-09 | Medium | Identity | Domain-join account remains enabled; quota unverified | Disable unused join account and verify/restrict machine account quota. |
| F-10 | Medium | Baseline | Local audit policy with missing categories | Centralize advanced auditing through GPO and verify effective policy. |
| F-11 | Low | Baseline | Failed logons recorded without alerts | Forward and correlate authentication and lockout events. |
| F-12 | Low | Endpoint | Defender disable-policy not configured | Explicitly enforce antivirus policy and verify runtime protection. |
| F-13 | Low | Endpoint | Duplicate firewall configuration; host-level RDP restriction unverified | Consolidate policy and verify source-scoped RDP rules. |
| F-14 | Low | Endpoint | Only NLA independently verified among RDP security settings | Read back effective encryption, RPC, password prompt and security-layer settings. |
| F-15 | Low | Endpoint | PowerShell logging evidence incomplete | Verify ordinary script-block events, module logging and protected transcript files. |
| F-16 | Low | Endpoint | Idle-lock behavior untested | Perform controlled idle test and record lock evidence. |
| F-17 | Informational | Endpoint | Member server represents workstation | Document limitation; add Windows client for realistic validation. |
| F-18 | Low | Kerberos | Allowed encryption types not explicitly configured | Assess compatibility and audit ticket encryption before enforcing AES policy. |
| F-19 | Informational | Kerberos | New lab krbtgt key not rotated | Document controlled key rotation and recovery procedure. |
| F-20 | Informational | Identity | Disabled Guest password never expires | Keep Guest disabled; review baseline. |
| F-21 | Informational | ACL | Operator groups have object creation/deletion ACEs | Verify membership including Print Operators; review delegation need. |
| F-22 | Informational | ACL | Three domain-root extended rights unresolved | Resolve rights GUIDs and review justification. |
| F-23 | Low | ACL | Expected replication principals but missing audit coverage | Minimize privileged memberships; configure directory access auditing and appropriate SACLs. |
| F-24 | Informational | GPO | Default Domain Policy custom permissions unresolved | Inspect exact policy ACL rights. |
| F-25 | Informational | Baseline | Password and lockout baseline with recovery caveats | Review privileged policy and monitored recovery access. |
| F-26 | Medium | Detection | No centralized log forwarding or alerting | Deploy approved collectors and validate detection rules in a later phase. |
