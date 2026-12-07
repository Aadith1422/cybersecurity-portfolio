# V-API VAPT findings

Source: V-API_VAPT/vapi_vapt_report.md (5 March 2026 as written). Local Docker training lab. Ratings are source ratings, not independent CVSS assessments.

| ID | Finding | Severity | Reported observation | Recommended control |
| --- | --- | --- | --- | --- |
| API-01 | Broken object level authorization | High | Cross-account object access reported | Verify ownership and permissions for every object. |
| API-02 | Sensitive data exposure | High | Sensitive fields and tokens reported in responses | Return allowlisted fields; never return session secrets unnecessarily. |
| API-03 | Information disclosure | Medium | Internal identifiers exposed in comment responses | Remove internal identifiers and debug fields. |
| API-04 | Improper error handling | Medium | Invalid OTP input returned HTTP 500 | Validate input and return controlled client errors; keep diagnostic details internal. |
| API-05 | Excessive data exposure | High | User-list response contained unnecessary sensitive fields | Use response schemas and object/property authorization. |
| API-06 | Lack of rate limiting | Medium | Repeated OTP requests processed without throttling in test window | Apply account- and source-aware limits and monitor repeated failures. |

Repeated requests demonstrate only the tested window. HTTP 500 does not by itself prove internal data disclosure.
