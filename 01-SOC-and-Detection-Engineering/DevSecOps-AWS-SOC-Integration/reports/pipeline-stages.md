# Final pipeline stages

Source: report pp. 9–11. Build #59 passed all 22 stages and post actions.

| # | Stage |
|---:|---|
| 1 | Checkout Source Code |
| 2 | Gitleaks Secret Scanning |
| 3 | Checkov IaC Security Scanning |
| 4 | Terraform Format Check |
| 5 | Checkov Terraform Security Gate |
| 6 | Setup Python Environment |
| 7 | Unit Tests and Coverage |
| 8 | SonarQube Cloud SAST |
| 9 | Trivy SCA Vulnerability Report |
| 10 | Trivy SCA Security Gate |
| 11 | Syft SBOM Generation |
| 12 | Docker Image Build or Selection |
| 13 | Trivy Docker Image Scan |
| 14 | Trivy Docker Image Security Gate |
| 15 | Terraform Init and Plan |
| 16 | Deploy Flask to Staging |
| 17 | OWASP ZAP Post-Deployment DAST |
| 18 | DAST Security Gate |
| 19 | Manual Deployment Approval |
| 20 | Pre-Deployment Backup |
| 21 | Pre-Apply Security Verification |
| 22 | Secure Terraform Apply |

Post actions archive artifacts, emit selected SOC security events and clean up. Stages are sequential; concurrency and restart-from-stage are disabled. Secrets are provided by Jenkins credentials. Gitleaks blocks leaks, SAST blocks quality-gate failure, SCA/image gates block CRITICAL, and DAST gate blocks HIGH. HIGH image findings are reported, not blocked. Checkov policy coverage must be complete. The plan and immutable image identity are revalidated before exact saved-plan application.

![Pipeline view](../screenshots/jenkins-stage-view.png)
