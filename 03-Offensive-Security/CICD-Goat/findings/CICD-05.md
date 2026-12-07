# CICD-05 - Dodo

| Field | Value |
|---|---|
| Difficulty | Moderate |
| Points | 200 |
| OWASP CICD-SEC | 7 |
| Proposed production-impact rating | High (context-dependent) |
| Original report pages | 24-30 |
| Status | Reported lab finding; remediation not verified |

## Observation
LocalStack S3 public access was detected after infrastructure changes, but the scan did not fail the pipeline. The report also records sensitive output.

## Potential impact
Potential unauthorized data access if equivalent configuration reaches a real cloud environment.

## Recommended controls
Enforce public-access blocking, pre-apply policy checks and fail-closed deployment gates; monitor drift independently.

## SOC detection opportunities
Correlate S3 access policy changes, public access findings and successful builds with policy violations.

## Proposed safe retest
Test a synthetic prohibited plan; confirm apply is blocked and no public resource is created.
