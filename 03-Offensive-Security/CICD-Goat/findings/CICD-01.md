# CICD-01 - White Rabbit

| Field | Value |
|---|---|
| Difficulty | Easy |
| Points | 100 |
| OWASP CICD-SEC | 4, 6 |
| Proposed production-impact rating | High (context-dependent) |
| Original report pages | 2-8 |
| Status | Reported lab finding; remediation not verified |

## Observation
Untrusted pull-request pipeline code executed with access to a protected build credential. Console masking did not prevent disclosure.

## Potential impact
Unauthorized access to CI secrets; downstream compromise if the credentials have broader privileges.

## Recommended controls
Use trusted pipeline definitions and isolated credential-free PR builds; restrict secret scopes and require reviews.

## SOC detection opportunities
Alert on pipeline-definition changes, credential-binding changes and unexpected secret-like output; correlate with PR identity.

## Proposed safe retest
Verify untrusted PR jobs cannot access protected credentials using a harmless test marker.
