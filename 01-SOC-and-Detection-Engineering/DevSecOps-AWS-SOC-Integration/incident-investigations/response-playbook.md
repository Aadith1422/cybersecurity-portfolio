# Incident response playbook

Source: original report pp. 44–45. Preparation → detection → analysis → containment → eradication → recovery → lessons learned. Monitoring supports detection and analysis; disruptive actions require human approval. These are recommended response procedures, not a claim all were executed.

| Incident | Recommended response |
|---|---|
| Brute force | Review authentication history and source attribution; throttle or block verified malicious sources with approval. |
| Unauthorized admin access | Confirm RBAC and account activity; revoke access if justified. |
| Container execution | Compare with approved builds; isolate only if malicious activity confirmed. |
| Gate failure | Keep deployment blocked, investigate, fix and rerun. |
| Vulnerability findings | Prioritize CVEs, patch, rebuild and rescan. |
| File integrity | Compare Git history and hashes; restore trusted files if tampering established. |
