# CICD-04 - Twiddledum

| Field | Value |
|---|---|
| Difficulty | Moderate |
| Points | 200 |
| OWASP CICD-SEC | 3 |
| Proposed production-impact rating | High (context-dependent) |
| Original report pages | 17-24 |
| Status | Reported lab finding; remediation not verified |

## Observation
A mutable dependency reference and shared build-secret context allowed dependency code to expose a lab credential.

## Potential impact
Compromised dependencies could access build data or alter outputs.

## Recommended controls
Use immutable approved dependencies, lockfiles, integrity verification and secret-free dependency installation; protect releases.

## SOC detection opportunities
Monitor dependency and lockfile changes, package provenance failures and unusual build output.

## Proposed safe retest
Confirm unapproved dependency changes fail validation and dependency jobs have no release credentials.
