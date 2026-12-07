# CICD-02 - Duchess

| Field | Value |
|---|---|
| Difficulty | Easy |
| Points | 100 |
| OWASP CICD-SEC | 6 |
| Proposed production-impact rating | High (context-dependent) |
| Original report pages | 8-12 |
| Status | Reported lab finding; remediation not verified |

## Observation
A publishing token was retained in repository history. The report records 696 commits in HEAD history, 570 commits scanned and 11 scanner findings; the counts refer to different reported scopes.

## Potential impact
Possible unauthorized publishing or package tampering if a token is active and sufficiently privileged.

## Recommended controls
Revoke or rotate exposed tokens; scan history and new commits, use scoped short-lived publishing credentials and controlled release workflows.

## SOC detection opportunities
Review secret-scanning alerts and correlate publishing activity with approved release jobs.

## Proposed safe retest
Confirm rotation at the provider, then rescan current files and history; test secret scanning with a synthetic marker.
