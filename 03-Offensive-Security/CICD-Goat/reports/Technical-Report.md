# CI/CD Goat - Technical assessment

**Aadith C H | Source report: 19 November 2026**

## Scope and methodology
Six intentionally vulnerable CI/CD challenges were documented in a controlled training lab. Assessment themes include source history review, pipeline trust and execution isolation, dependency trust, IaC policy and agent authentication. The public report summarizes observations and defensive outcomes rather than reproducing exploitation instructions.

## Findings
### CICD-01 - White Rabbit
Difficulty: Easy; points: 100; OWASP CICD-SEC: 4, 6; original pages 2-8.

Untrusted pull-request pipeline code executed with access to a protected build credential. Console masking did not prevent disclosure.

**Impact:** Unauthorized access to CI secrets; downstream compromise if the credentials have broader privileges.

**Mitigation:** Use trusted pipeline definitions and isolated credential-free PR builds; restrict secret scopes and require reviews.

### CICD-02 - Duchess
Difficulty: Easy; points: 100; OWASP CICD-SEC: 6; original pages 8-12.

A publishing token was retained in repository history. The report records 696 commits in HEAD history, 570 commits scanned and 11 scanner findings; the counts refer to different reported scopes.

**Impact:** Possible unauthorized publishing or package tampering if a token is active and sufficiently privileged.

**Mitigation:** Revoke or rotate exposed tokens; scan history and new commits, use scoped short-lived publishing credentials and controlled release workflows.

### CICD-03 - Cheshire Cat
Difficulty: Moderate; points: 200; OWASP CICD-SEC: 1; original pages 12-17.

The Jenkins controller accepted build execution and a controller-local lab artifact was exposed.

**Impact:** Build code may reach sensitive orchestration files and configuration, depending on permissions.

**Mitigation:** Disable controller build executors; isolate disposable agents and restrict sensitive scheduling targets.

### CICD-04 - Twiddledum
Difficulty: Moderate; points: 200; OWASP CICD-SEC: 3; original pages 17-24.

A mutable dependency reference and shared build-secret context allowed dependency code to expose a lab credential.

**Impact:** Compromised dependencies could access build data or alter outputs.

**Mitigation:** Use immutable approved dependencies, lockfiles, integrity verification and secret-free dependency installation; protect releases.

### CICD-05 - Dodo
Difficulty: Moderate; points: 200; OWASP CICD-SEC: 7; original pages 24-30.

LocalStack S3 public access was detected after infrastructure changes, but the scan did not fail the pipeline. The report also records sensitive output.

**Impact:** Potential unauthorized data access if equivalent configuration reaches a real cloud environment.

**Mitigation:** Enforce public-access blocking, pre-apply policy checks and fail-closed deployment gates; monitor drift independently.

### CICD-06 - Hearts
Difficulty: Hard; points: 300; OWASP CICD-SEC: 1, 6; original pages 30-35.

Agent-management permissions and weak SSH host verification exposed a system-scoped lab credential. The report describes a successful challenge submission.

**Impact:** Possible credential compromise through unauthorized agent configuration; downstream impact depends on credential privileges.

**Mitigation:** Limit node management, restrict credential use to approved agents, enforce pinned host keys and outbound allowlists, rotate exposed credentials.

## Conclusion
Six documented challenges, 1,100 points, five primary risk categories. The recurring lesson is that code trust, identity permissions and credential use need consistent enforcement. Detection is insufficient without a blocking policy where appropriate. Findings are report-derived; proposed fixes and detection ideas were not tested. See [validation](../evidence/validation.md) and [OWASP mapping](../evidence/owasp-mapping.md).
