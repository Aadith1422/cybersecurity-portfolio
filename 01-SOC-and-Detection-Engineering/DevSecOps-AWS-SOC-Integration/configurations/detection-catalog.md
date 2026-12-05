# Wazuh detection catalog

Source: report pp. 37–39. This is a descriptive catalog, not executable Wazuh XML.

## FIM

| Rule | Event | Level |
|---|---|---:|
| 550 | Checksum changed | 7 |
| 553 | File deleted | 7 |
| 554 | File added | 5 |

## Docker

| Rule | Event | Level |
|---|---|---:|
| 110200 | Create/start | 3 |
| 110201 | Stop/die/destroy | 5 |
| 110202 | Non-healthcheck exec started | 7 |
| 110203 | Kill | 5 |
| 110204 | Health status | 5 |
| 110205 | Pause/unpause/restart | 5 |
| 110206 | OOM | 10 |
| 110207 | Recognized healthcheck exec | 3 |
| 110208 | Exec create/completion suppression | 0 |
| 110209 | Unhealthy | 10 |

## Flask

| Rule | Event | Level |
|---|---|---:|
| 110300 | Login success | 3 |
| 110301 | Staging login failure | 5 |
| 110302 | Registration | 3 |
| 110303 | Logout | 3 |
| 110304 | Authentication required | 5 |
| 110305 | Unauthorized admin access | 10 |
| 110306 | CSRF failure | 7 |
| 110307 | Student created | 3 |
| 110308 | Student updated | 5 |
| 110309 | Student deleted | 7 |
| 110310 | Deployed login failure | 5 |
| 110311 | Repeated staging login failures | 10 |
| 110312 | Repeated deployed login failures | 10 |

## Jenkins

| Rule | Event | Level |
|---|---|---:|
| 110400 | Security gate failed | 8 |
| 110401 | Scanner failed | 7 |
| 110402 | CRITICAL vulnerabilities | 12 |
| 110403 | HIGH vulnerabilities | 7 |
| 110404 | Approval interrupted | 7 |
| 110405 | Precheck/backup failed | 8 |
| 110406 | Staging deployment failed | 8 |
| 110407 | Secure deployment failed | 10 |
| 110408 | Verified deployment successful | 3 |
| 110409 | Rollback successful | 5 |
| 110410 | Deployment interrupted | 10 |

Brute-force rules 110311/110312 correlate five failed logins in 60 seconds from the same observed source, separately for staging/deployed, MITRE T1110. Rule 550 is mapped in the report to T1565.001. Docker gateway attribution is limited; no automatic IP blocking. FIM monitors the local project checkout, not all Jenkins workspaces. Twenty-five synthetic Jenkins rule tests were validated; genuine pipeline activity evidenced gate failure, HIGH findings and deployment success, not every rule.
