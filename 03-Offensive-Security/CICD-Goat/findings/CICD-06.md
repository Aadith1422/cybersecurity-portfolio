# CICD-06 - Hearts

| Field | Value |
|---|---|
| Difficulty | Hard |
| Points | 300 |
| OWASP CICD-SEC | 1, 6 |
| Proposed production-impact rating | High (context-dependent) |
| Original report pages | 30-35 |
| Status | Reported lab finding; remediation not verified |

## Observation
Agent-management permissions and weak SSH host verification exposed a system-scoped lab credential. The report describes a successful challenge submission.

## Potential impact
Possible credential compromise through unauthorized agent configuration; downstream impact depends on credential privileges.

## Recommended controls
Limit node management, restrict credential use to approved agents, enforce pinned host keys and outbound allowlists, rotate exposed credentials.

## SOC detection opportunities
Alert on new or modified agents, verification-policy changes and unexpected controller SSH destinations.

## Proposed safe retest
Verify unknown host keys fail closed and only authorized administrators can configure approved agent credentials.
