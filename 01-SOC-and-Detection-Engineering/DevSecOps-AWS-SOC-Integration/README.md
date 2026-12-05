# DevSecOps CI/CD Pipeline with AWS-Based SOC Integration

**Security engineering lab | Jenkins · Wazuh · AWS · Terraform · Docker**

[Application source repository](https://github.com/Aadith1422/DevSecOps-Flask-App) | [Public technical report (PDF)](reports/DevSecOps-Public-Report.pdf) | [Architecture](architecture/architecture.md)

## Overview

A Flask student-management application evolved from a 13-stage pipeline into a 22-stage security-focused delivery workflow with a centralized AWS-hosted Wazuh SOC. Automated scanning, fail-closed gates, controlled infrastructure changes and runtime telemetry connect preventive DevSecOps controls to detective SOC operations. Final validated build: **#59, 30 November 2026**; report dated 1 December 2026. This is a lab, not a production deployment.

## Results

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

## Architecture

![Local delivery and AWS SOC architecture](architecture/local-aws-architecture.png)

The application, Jenkins, Docker, local Terraform deployment and collectors run on Ubuntu. AWS hosts the Wazuh manager, indexer, dashboard and Filebeat. The agent forwards structured telemetry. Investigation and disruptive response decisions are human-led.

## Security engineering

- Gitleaks scans history; SonarCloud evaluates code and coverage; Trivy scans dependencies and container images; Syft produces CycloneDX SBOMs; Checkov verifies Dockerfile and Terraform policies; OWASP ZAP passively scans staging.
- Seven custom Docker policies are validated for coverage and results. Required missing, skipped or failed policies stop the build.
- Baseline and candidate Terraform plans restrict changes to the approved app container, protect network and persistent volume, and verify image/plan identity and approval context.
- Hardened non-root container, no privileged mode, no-new-privileges, dropped capabilities, local-only exposure, resource limits and bounded logs.
- Manual approval, pre-deployment backup, verified saved-plan apply, runtime checks, and controlled rollback to an approved rescanned image.

![Final Jenkins stage view](screenshots/jenkins-stage-view.png)

## SOC investigations

| Case | Scenario | Rule / level | Classification |
|---|---|---|---|
| [SOC-INC-001](incident-investigations/SOC-INC-001.md) | Brute-force authentication | 110311 / 10 | Authorized simulation (TP) |
| [SOC-INC-002](incident-investigations/SOC-INC-002.md) | Unauthorized administrator access | 110305 / 10 | Authorized access-control test (TP) |
| [SOC-INC-003](incident-investigations/SOC-INC-003.md) | Docker runtime command execution | 110202 / 7 | Likely benign positive |
| [SOC-INC-004](incident-investigations/SOC-INC-004.md) | Jenkins security gate failure | 110400 / 8 | Genuine pipeline failures (TP) |
| [SOC-INC-005](incident-investigations/SOC-INC-005.md) | Container vulnerability findings | 110403 / 7 | Reported exposure (TP) |
| [SOC-INC-006](incident-investigations/SOC-INC-006.md) | File integrity modification | 550 / 553 / 554; 5–7 | Verified benign positive |

The cases include controlled tests, operational failures, exposure and benign activity; they are not six confirmed attacks.

## Evidence highlights

![SonarCloud final dashboard](screenshots/sonarcloud-final.png)

![Custom Terraform security policies](screenshots/checkov-policy-gate.png)

![Jenkins tests and combined coverage](screenshots/combined-coverage.png)

![Wazuh pipeline gate failure alerts](screenshots/jenkins-gate-failures.png)

## Documentation

- [Pipeline stages and gates](reports/pipeline-stages.md)
- [Detailed technical report](reports/Technical-Report.md)
- [Detection catalog](configurations/detection-catalog.md)
- [SOC evidence and validation](evidence/detection-validation.md)
- [Response playbook](incident-investigations/response-playbook.md)
- [Automation script inventory](scripts/README.md)
- [Screenshot evidence index](screenshots/EVIDENCE.md)
- [Public technical report (PDF)](reports/DevSecOps-Public-Report.pdf)

## Open findings and boundaries

54 HIGH image findings remain open; DAST is passive and unauthenticated. Automatic rollback and disruptive containment were not implemented. See the [technical report](reports/Technical-Report.md) for remaining risks and evidence limitations.

## Source and evidence

Documentation extracted from *DevSecOps-Final-Report.pdf* (56 pages, 1 December 2026). Selected original screenshots and the source diagram are cropped from the report, with source pages indexed. The public report is a reconstructed summary, not the original full report. Executable source is linked rather than recreated. All security testing was conducted in a controlled lab.
