# Remediation and safe retesting

All controls below are recommendations; no post-remediation evidence was supplied. Prioritize credential rotation and isolation first. Use a disposable authorized environment and harmless test markers.

## CICD-01 - White Rabbit
**Remediation:** Use trusted pipeline definitions and isolated credential-free PR builds; restrict secret scopes and require reviews.

**Acceptance check:** Verify untrusted PR jobs cannot access protected credentials using a harmless test marker.

## CICD-02 - Duchess
**Remediation:** Revoke or rotate exposed tokens; scan history and new commits, use scoped short-lived publishing credentials and controlled release workflows.

**Acceptance check:** Confirm rotation at the provider, then rescan current files and history; test secret scanning with a synthetic marker.

## CICD-03 - Cheshire Cat
**Remediation:** Disable controller build executors; isolate disposable agents and restrict sensitive scheduling targets.

**Acceptance check:** Confirm controller has zero build executors and untrusted jobs run only on isolated agents.

## CICD-04 - Twiddledum
**Remediation:** Use immutable approved dependencies, lockfiles, integrity verification and secret-free dependency installation; protect releases.

**Acceptance check:** Confirm unapproved dependency changes fail validation and dependency jobs have no release credentials.

## CICD-05 - Dodo
**Remediation:** Enforce public-access blocking, pre-apply policy checks and fail-closed deployment gates; monitor drift independently.

**Acceptance check:** Test a synthetic prohibited plan; confirm apply is blocked and no public resource is created.

## CICD-06 - Hearts
**Remediation:** Limit node management, restrict credential use to approved agents, enforce pinned host keys and outbound allowlists, rotate exposed credentials.

**Acceptance check:** Verify unknown host keys fail closed and only authorized administrators can configure approved agent credentials.
