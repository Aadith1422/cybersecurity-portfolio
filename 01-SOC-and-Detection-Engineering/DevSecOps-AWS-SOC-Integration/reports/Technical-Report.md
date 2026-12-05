# Technical report — portfolio extraction

Source: final report, 1 December 2026, 56 pages; Build #59 (30 November). Scope: functional lab. Full source repository: https://github.com/Aadith1422/DevSecOps-Flask-App.

## Results (original report pp. 4–5, 49–50)
| Metric | Reported result |
|---|---|
| Main stages | 13 → 22 |
| Automated tests | 313 pytest + 7 policy tests = 320 |
| Combined Python coverage | ~95% (841 statements, 44 missed) |
| SonarCloud coverage | 53.5% → 94.8%; A security rating |
| SonarCloud issues | 0 security issues; 82 overall; 1 analysis warning |
| Required Checkov policies | 7/7 passed; none failed or skipped |
| Container image findings | 0 CRITICAL; 54 HIGH per image (builds 57 and 59) |
| DAST findings | 0 HIGH / 1 MEDIUM / 3 LOW / 1 INFO |
| AWS resources | 12 managed + 3 data sources |
| SOC investigations | 6 reviewed scenarios |
| Healthy app containers | 2 at final validation |

## Application and delivery (pp. 8–20)
Flask student management supports registration, login/logout, dashboard, CRUD and health checks. Flask-Login, hashed passwords, Flask-WTF CSRF protection, RBAC, HttpOnly/SameSite cookies, environment secrets and structured logs excluding credentials and raw form data support secure behavior. Gunicorn runs in Docker with persistent SQLite. See [22 stages](pipeline-stages.md).

Gitleaks scanned 45 commits with no leaks in Build #59 (project record; earlier screenshot from #21). SonarCloud coverage improved from 53.5% to 94.8%. Build #56 failed because duplicated new code exceeded 3%; refactoring emitSocEvent reduced duplication without bypassing the gate, and #57 passed. Generated ZAP reports were excluded from source analysis. ZAP uses a temporary Docker network, health readiness and passive baseline scan, then a separate HIGH-blocking gate. Final counts come from project record; screenshot is historical. Trivy separates report generation and CRITICAL gates; Syft generates CycloneDX JSON inventory and release-image SBOM evidence.

## Policy testing and hardening (pp. 21–26)
Checkov enforces seven custom container policies: no privileged mode, non-root, loopback, memory limit, health check, no privilege escalation and dropped capabilities. The coverage gate rejects missing, skipped, failed, wrong-resource or malformed results. Build #59: 313 pytest tests and seven policy tests, 320 total; combined coverage ~95% (841 statements, 44 missed). Docker controls include non-root, no-new-privileges, all capabilities dropped in Terraform-managed deployment, 512 MiB memory, CPU shares 512, local ports, persistent volume, health check, hash-validated dependency lock and json-file logs (10m × 3).

## Deployment and rollback (pp. 26–32)
Baseline plan returned NO_CHANGES; candidate returned REPLACE_APPLICATION (one addition, zero updates, one destruction; exit code 2 indicates changes). Network and volume protected. Dynamic MAC drift from legitimate restart was narrowly handled with regression tests rather than bypassing the gate. Saved plan fingerprint, image identity, release artifacts, provider integrity, approval context and state are revalidated. Manual approval precedes state and SQLite backup, checksum/integrity checks and secure apply. Runtime verification checks actual deployment, including image, health, controls and data. Build #52 selected an existing approved image, rescanned it and successfully verified deployment; rollback is manually authorized, not automatic.

## AWS SOC and detection (pp. 33–39)
Terraform managed 12 AWS resources plus three data sources. Wazuh server 4.14.11 and Ubuntu agent 4.14.7 as reported. Dedicated EC2/VPC, encrypted EBS, IMDSv2 and trusted /32 ingress; dashboard tunneled. Wazuh decodes structured Docker, Flask and Jenkins events and monitors local source files via FIM. Twenty-five synthetic Jenkins rule tests were validated, and gate failure, HIGH findings and deployment success were verified via genuine activity. A collector cursor fix addressed delayed events after container replacement; four regression tests passed, but a further full replacement test was not documented. See [detection catalog](../configurations/detection-catalog.md).

## SOC investigations (pp. 40–45)
| Case | Scenario | Rule / level | Classification |
|---|---|---|---|
| [SOC-INC-001](../incident-investigations/SOC-INC-001.md) | Brute-force authentication | 110311 / 10 | Authorized simulation (TP) |
| [SOC-INC-002](../incident-investigations/SOC-INC-002.md) | Unauthorized administrator access | 110305 / 10 | Authorized access-control test (TP) |
| [SOC-INC-003](../incident-investigations/SOC-INC-003.md) | Docker runtime command execution | 110202 / 7 | Likely benign positive |
| [SOC-INC-004](../incident-investigations/SOC-INC-004.md) | Jenkins security gate failure | 110400 / 8 | Genuine pipeline failures (TP) |
| [SOC-INC-005](../incident-investigations/SOC-INC-005.md) | Container vulnerability findings | 110403 / 7 | Reported exposure (TP) |
| [SOC-INC-006](../incident-investigations/SOC-INC-006.md) | File integrity modification | 550 / 553 / 554; 5–7 | Verified benign positive |

## Retention (pp. 45–47)
Local logrotate daily with 30 rotations, compression, skip empty/missing, restricted permissions. Wazuh ISM configured 30-day index-age deletion; attached to two existing indices. Daily archive-retention timer excludes active and multiply-linked files. Dry run reported but no screenshot supplied; expiry and new-index attachment not fully verified. Thirty rotations do not guarantee 30 calendar days.

## Limitations and follow-up (pp. 51–52)
- Image scans retained 54 HIGH findings per image; zero CRITICAL does not mean vulnerability-free.
- Wazuh endpoint scan reported 98 CRITICAL, 1,127 HIGH, 1,496 MEDIUM and 357 LOW findings, distinct from image findings; not necessarily unique CVEs. Ubuntu CIS assessment was 48% (119 passed, 126 failed, 34 N/A).
- SonarCloud retained 82 overall issues and one analysis warning; zero security issues applies only to that analysis.
- ZAP is an unauthenticated passive baseline scan. CSP, Permissions-Policy, Cross-Origin-Resource-Policy and X-Content-Type-Options findings remain, along with cacheability information.
- GitHub webhooks and automatic rollback were deferred; rollback is manually authorized. No automatic disruptive containment was implemented.
- Wazuh is single-node; AWS egress is unrestricted. Local deployment is not fully cloud-native.
- Docker gateway obscures source IP; collector lacks full raw-command and operator attribution, relies on privileged socket access, and does not persist cursors or guarantee replay/exactly-once delivery.
- Build 58 root cause unconfirmed. Backup evidence used an empty database; populated restore not demonstrated.
- Retention expiry/new-index attachment and Docker size-triggered rollover were not fully verified.

Priorities: remediate and rescan HIGH/endpoint findings; expand DAST, strengthen collector identity and replay, validate populated restore and retention, tighten egress, add image signing and controlled approval for future containment.

## Evidence provenance
Report screenshots span different builds. The final Gitleaks and image scanner counts and final DAST counts are project-record values rather than corresponding Build #59 scanner screenshots. Selected screenshots in this portfolio are source-report extracts; no screenshots or raw alert records were fabricated.
