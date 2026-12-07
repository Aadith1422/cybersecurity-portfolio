# Juice Shop Findings

## JS-01 — DOM-based XSS

- **OWASP 2025:** A05 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports a browser alert in search functionality.
- **Recommended remediation:** Use safe DOM APIs, context-aware encoding and CSP as defense in depth.
- **Proposed retest:** Untrusted input remains inert.

## JS-02 — SQL injection authentication bypass

- **OWASP 2025:** A05 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports administrative authentication and a returned token without valid password.
- **Recommended remediation:** Parameterize database queries; enforce server-side authentication.
- **Proposed retest:** Invalid credentials never create an authenticated session.

## JS-03 — Weak password and repeated login attempts

- **OWASP 2025:** A07 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports successful guessing and multiple attempts; cropped completion banner corroborates password-strength challenge.
- **Recommended remediation:** Block common passwords; use adaptive throttling and MFA.
- **Proposed retest:** Weak credentials rejected; repeated failures throttled.

## JS-04 — Insecure password recovery

- **OWASP 2025:** A07 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports password reset via a weak security question.
- **Recommended remediation:** Use expiring single-use recovery tokens and verified recovery channels.
- **Proposed retest:** Recovery requires proof of control of the verified channel.

## JS-05 — Administrative route discovery

- **OWASP 2025:** A01 (conditional) (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Route discovered in client JavaScript and accessible in browser; low-privilege server-side authorization not independently established.
- **Recommended remediation:** Enforce server-side RBAC on all administrative actions.
- **Proposed retest:** Non-admin access to protected operations denied; route visibility alone not failure.

## JS-06 — IDOR in basket access

- **OWASP 2025:** A01 (portfolio mapping)
- **Source severity:** Not rated
- **Evidence:** Source reports another user’s basket returned to a normal user.
- **Recommended remediation:** Enforce object-level authorization and ownership checks on server.
- **Proposed retest:** Cross-account requests return denial without data.
