# Defensive remediation and retest plan

| Control area | Recommended remediation | Proposed acceptance test |
|---|---|---|
| Embedded credentials | Remove embedded secrets; rotate exposed real credentials; enforce server-side authentication | Release binary secret review and rejected unauthorized requests |
| IPC and deep links | Minimize exports; permission and authorization checks; allowlist URI destinations | Unauthorized caller denied; malformed inputs rejected |
| Storage and sessions | Minimize persistence; use platform-protected keys and storage; revoke sessions server-side | No sensitive plaintext; logout invalidates session |
| SQL and WebView | Parameterized queries; trusted origins; restrict WebView features | Untrusted inputs rejected without unsafe execution |
| TLS and ATS | Require valid TLS; reject invalid certificates; restrict exceptions; evaluate pinning with safe rotation | Invalid trust chain rejected; legitimate connections succeed |
| Crypto | Modern reviewed algorithms and appropriate KDF parameters; no embedded keys | Review parameters and test approved crypto paths |
| Release hardening | Release signing; disable debugging; restrict backups; minimize permissions and logging | Release manifest/signature and log review |
| Cloud identifiers | Enforce least privilege and authenticated cloud access | Unauthorized identity requests denied |

These are proposed controls and acceptance tests, not implemented fixes. Root detection and pinning are defense-in-depth, not substitutes for backend authorization.
