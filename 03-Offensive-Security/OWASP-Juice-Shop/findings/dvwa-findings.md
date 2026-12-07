# Dvwa Findings

## DV-01 — SQL injection

- **OWASP 2025:** A05 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports database/table enumeration and extraction of lab records.
- **Recommended remediation:** Parameterized queries and least-privilege database account.
- **Proposed retest:** Queries treat supplied values as data; no cross-record exposure.

## DV-02 — Reflected XSS

- **OWASP 2025:** A05 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports manual alert and XSStrike scan with 3,072 generated payloads; cropped alert evidence included.
- **Recommended remediation:** Contextual output encoding; safe rendering and CSP.
- **Proposed retest:** Input remains inert in browser.

## DV-03 — Stored XSS

- **OWASP 2025:** A05 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports persistent script execution; original screenshot described as optional.
- **Recommended remediation:** Safe encoding at display; sanitize intended rich HTML.
- **Proposed retest:** Stored input displays without execution.

## DV-04 — OS command injection

- **OWASP 2025:** A05 (portfolio mapping)
- **Source severity:** Critical
- **Evidence:** Source reports execution under web service identity; full host compromise not demonstrated.
- **Recommended remediation:** Avoid shell execution; use native APIs and strict typed validation.
- **Proposed retest:** Unexpected input rejected; no shell side effects.

## DV-05 — Weak/default credentials

- **OWASP 2025:** A07 (portfolio mapping)
- **Source severity:** High (report overall)
- **Evidence:** Source reports successful default-credential login.
- **Recommended remediation:** Remove defaults and enforce strong password controls.
- **Proposed retest:** Default credentials rejected.

## DV-06 — Brute-force susceptibility

- **OWASP 2025:** A07 (portfolio mapping)
- **Source severity:** High (report overall)
- **Evidence:** Source reports successful weak-password identification in small attempt set; no comprehensive throttling test.
- **Recommended remediation:** Adaptive rate limits and monitored lockout policy.
- **Proposed retest:** Repeated failures trigger throttling; legitimate recovery remains available.

## DV-07 — Session fixation indicator

- **OWASP 2025:** A07 (portfolio mapping)
- **Source severity:** High (report overall)
- **Evidence:** Session identifier reportedly unchanged across login; attacker-controlled fixation not demonstrated.
- **Recommended remediation:** Rotate session ID on authentication and privilege change.
- **Proposed retest:** Pre-authentication session ID becomes invalid.

## DV-08 — Logout session invalidation

- **OWASP 2025:** A07 (portfolio mapping)
- **Source severity:** Not applicable
- **Evidence:** Source reports old session rejected following logout; control passed in tested case.
- **Recommended remediation:** Retain server-side session invalidation and expiration.
- **Proposed retest:** Old session fails after logout.
