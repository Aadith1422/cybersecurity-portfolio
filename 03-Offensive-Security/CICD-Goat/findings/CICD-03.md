# CICD-03 - Cheshire Cat

| Field | Value |
|---|---|
| Difficulty | Moderate |
| Points | 200 |
| OWASP CICD-SEC | 1 |
| Proposed production-impact rating | High (context-dependent) |
| Original report pages | 12-17 |
| Status | Reported lab finding; remediation not verified |

## Observation
The Jenkins controller accepted build execution and a controller-local lab artifact was exposed.

## Potential impact
Build code may reach sensitive orchestration files and configuration, depending on permissions.

## Recommended controls
Disable controller build executors; isolate disposable agents and restrict sensitive scheduling targets.

## SOC detection opportunities
Alert on controller-local build execution and unexpected changes to node configuration.

## Proposed safe retest
Confirm controller has zero build executors and untrusted jobs run only on isolated agents.
