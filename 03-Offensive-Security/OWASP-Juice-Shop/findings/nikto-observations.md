# Nikto Observations

## NK-01 — Missing X-Frame-Options

- **OWASP 2025:** A02 (portfolio mapping)
- **Source severity:** Medium
- **Evidence:** Reported missing header; exploitability depends on CSP frame-ancestors and framing context.
- **Recommended remediation:** Enforce frame-ancestors or suitable X-Frame-Options.
- **Proposed retest:** Untrusted origins cannot frame protected pages.

## NK-02 — Missing HttpOnly cookie attribute

- **OWASP 2025:** A02 / A07 (portfolio mapping)
- **Source severity:** Medium
- **Evidence:** Reported cookie flag missing; sensitivity and context require review.
- **Recommended remediation:** Set HttpOnly on sensitive session cookies; use Secure and SameSite as appropriate.
- **Proposed retest:** Session cookie flags verified in responses.

## NK-03 — Server version disclosure

- **OWASP 2025:** A02 (portfolio mapping)
- **Source severity:** Low
- **Evidence:** Apache version reported in response.
- **Recommended remediation:** Minimize unnecessary banners and keep server patched.
- **Proposed retest:** Unnecessary version disclosure removed.

## NK-04 — Directory indexing

- **OWASP 2025:** A02 (portfolio mapping)
- **Source severity:** Medium
- **Evidence:** Report describes accessible directory listings.
- **Recommended remediation:** Disable unnecessary listing and restrict protected resources.
- **Proposed retest:** Directory listings unavailable to unauthorized users.

## NK-05 — Potentially sensitive file exposure

- **OWASP 2025:** A02 (portfolio mapping)
- **Source severity:** Medium
- **Evidence:** Default/readme and login paths reported; login path alone is not sensitive exposure.
- **Recommended remediation:** Remove unnecessary files; verify authorization and content sensitivity.
- **Proposed retest:** Protected files not accessible anonymously.

## NK-06 — robots.txt disclosure

- **OWASP 2025:** A02 (conditional) (portfolio mapping)
- **Source severity:** Low
- **Evidence:** Paths listed; file is intentionally public, not an access-control mechanism.
- **Recommended remediation:** Enforce authorization regardless of robots directives.
- **Proposed retest:** Restricted paths reject unauthorized requests.

## NK-07 — ETag information disclosure

- **OWASP 2025:** A02 (conditional) (portfolio mapping)
- **Source severity:** Low
- **Evidence:** Source alleges inode disclosure; actual ETag composition not established.
- **Recommended remediation:** Review ETag configuration and minimize sensitive metadata.
- **Proposed retest:** Header does not reveal sensitive internal identifiers.
