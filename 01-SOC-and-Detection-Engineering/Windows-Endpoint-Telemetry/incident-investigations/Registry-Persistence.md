# Case WIN-01 | Registry Run key persistence

**Primary technique:** T1547.001. Supporting technique: T1112.

**Scope:** authorized Atomic Red Team lab simulation. Source report section 4, figures 2–5.

## Investigation
- A baseline showed normal update-related process activity before the test.
- Event ID 13 showed a registry value-set operation by `reg.exe`, PID 4784, with Sysmon tag `T1060,RunKey` (legacy identifier).
- Event ID 1 linked the registry utility to a command-shell parent and the reported autorun modification at 04:43:30.
- The later removal operation at 04:45:36 and the cleanup tool output corroborated the cleanup attempt; no separate post-cleanup registry snapshot was supplied.
- The read-only inventory query at 04:39:59 ran in SYSTEM context and was classified as unrelated benign activity.

## Outcome
Confirmed authorized persistence simulation. The report supports a registry write, not proof of execution at a subsequent logon. No actual compromise was demonstrated.

## Defensive actions
Review target value, signer, parent process and user context. Compare autorun state with an approved baseline and remove unauthorized entries after investigation. Preserve raw logs for validation.

[Masked Event 13 screenshot](../screenshots/sysmon-registry-event-13.png)
