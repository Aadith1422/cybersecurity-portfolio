# Autonomous Cloud SOC, SIEM & SOAR Lab

**AI-assisted alert triage and automated AWS IAM containment**

Personal cybersecurity lab | AWS | Wazuh | Shuffle | TheHive | Groq | Python/Boto3

## Overview

Designed, deployed and validated a cloud-hosted SOC proof of concept integrating Linux and Windows endpoint telemetry with AWS CloudTrail control-plane events. Wazuh correlates events, Shuffle orchestrates threat intelligence enrichment and AI-assisted triage, TheHive tracks incidents, and Slack delivers analyst notifications. A scoped automated response detaches an over-privileged IAM policy for the validated critical IAM scenario.

Source: *SOC Architecture Project Report — Updated*, August 15, 2026; updated September 2, 2026. The documentation here is a sanitized extraction, not a claim of production operation.

## Project highlights

| Metric | Documented result |
|---|---|
| AWS EC2 instances | 4 |
| Active Wazuh endpoint agents | 2 |
| Validated scenarios | 5 (4 TP, 1 benign FP test) |
| Threat intelligence integrations | 3 |
| CloudTrail polling cadence | Approximately 60 seconds |
| Automated containment | IAM policy detachment confirmed successful |

## Architecture

```mermaid
flowchart TD
  L[Ubuntu endpoint] --> W[Wazuh SIEM]
  N[Windows endpoint / Sysmon] --> W
  C[AWS CloudTrail] --> S[S3 log bucket] --> W
  W --> H[Shuffle webhook and normalization]
  H --> A[AbuseIPDB]
  H --> V[VirusTotal]
  H --> U[URLScan.io]
  A --> T[Groq LLaMA AI triage]
  V --> T
  U --> T
  T --> R{TP / FP router}
  R -->|FP| F[TheHive low-priority tracking]
  R -->|Other TP| P[TheHive incident alert]
  R -->|Critical IAM TP| I[Scoped IAM containment via Boto3]
  I --> P
  P --> K[Slack analyst notifications]
  F -. Triage summary, no paging .-> K
```

See [architecture details](architecture/architecture.md).

## Technology stack

| Layer | Technology |
|---|---|
| Infrastructure | AWS EC2, VPC, Security Groups, S3, Docker |
| SIEM | Wazuh Manager, Indexer, Dashboard, agents |
| SOAR | Shuffle |
| AI triage | Groq API, LLaMA 3.3 70B |
| Threat intelligence | AbuseIPDB, VirusTotal, URLScan.io |
| Case management | TheHive 5 |
| Endpoint telemetry | Sysmon, Windows Security logs, Linux auth and Apache logs, FIM |
| Cloud telemetry and response | AWS CloudTrail, IAM, Python/Boto3 |
| Notifications | Slack |

## Validated scenarios

| Scenario | Rule | Verdict | Observed severity |
|---|---|---|---|
| A: SSH credential-access attempt | 5710 | TP | Low in Slack / Medium in TheHive |
| B: Windows administrator group change | 60154 | TP | Medium |
| C: Cron/FIM persistence | 550 | Not evidenced | — |
| D: Routine administrative sudo | 5402 | FP (benign) | Low |
| E: Synthetic multi-vector enrichment test | 100200 (synthetic) | TP | High |
| F: AWS IAM privilege escalation | 100102 | TP | Critical; containment succeeded |

Scenario E injected a synthetic alert into Shuffle and validated downstream enrichment, not independent Wazuh detection of a real compromise. Scenario C remains unvalidated. Windows log-clearing rule 63103 lacks a separately evidenced downstream alert.

## Featured incident: AWS IAM privilege escalation

CloudTrail recorded an administrative policy attachment to a lab role. Wazuh custom rule 100102 (level 13) detected the event, Shuffle processed the alert, and AI triage classified it as a critical true positive. A scoped Boto3 response detached the policy (HTTP 200). Post-response verification confirmed that only the original two policies remained. TheHive recorded the incident and Slack delivered a notification.

## Documentation

- [Download Project Report (PDF)](reports/SOC-Architecture-Public-Report.pdf)
- [Architecture and data flow](architecture/architecture.md)
- [Detection scenarios and validation](evidence/detection-validation.md)
- [Configuration notes](configurations/README.md)
- [Automation notes](scripts/README.md)
- [Original evidence index and publication checklist](screenshots/README.md)

## Limitations and future work

- Normalize severity across TheHive and Slack; calibrate AI severity against rule risk.
- Validate rule 63103 and the outstanding cron/FIM scenario.
- Fix the CloudTrail-specific AI output formatting issue in Slack.
- Expand cloud logging, evaluate AI triage against a labeled dataset, and introduce approval gates for broader response actions.
- The five selected tests are not a statistically representative model-accuracy benchmark.

## Skills demonstrated

SIEM deployment, endpoint and cloud telemetry, detection engineering, threat intelligence, alert triage, SOAR orchestration, incident management, IAM remediation, Python automation, cloud network segmentation and evidence-based validation.

All documented activity was conducted in a controlled lab. Original screenshots and full PDF require separate redaction before publication. No operational credentials or live webhook URLs are included.

## Implementation Evidence

### Wazuh Endpoint Monitoring

![Wazuh Active Agents](screenshots/wazuh-active-agents.png)

### Shuffle SOAR Workflow

![Shuffle Workflow](screenshots/shuffle-soar-workflow.png)

### TheHive SOC Dashboard

![TheHive Dashboard](screenshots/thehive-soc-dashboard.png)

### Automated AWS IAM Containment

![IAM Containment](screenshots/automated-iam-containment.png)

The automated containment workflow successfully detached
the excessive IAM policy, returning HTTP status 200.

## Project Reports

- [Public Technical Report (PDF)](reports/SOC-Architecture-Public-Report.pdf)
- [Detailed Technical Documentation](reports/Technical-Report.md)
- [Detection Validation](evidence/detection-validation.md)
- [Screenshot Evidence Index](screenshots/EVIDENCE.md)
