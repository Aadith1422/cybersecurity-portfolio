# SOC Incident Metrics & Operational KPI Dashboard

## Executive summary

Python-generated synthetic security alerts were indexed in AWS OpenSearch and displayed in a four-panel dashboard. Offline recalculation from all 1,500 supplied events confirms MTTD 5.896 minutes, MTTR 21.717 minutes, and 33.00% false-positive proportion. The data represents simulated activity, not actual attacks or analyst performance.

## Implementation

The generator produces 1,500 unique incident IDs with creation, detection and resolution timestamps, category, disposition and severity. It saves CSV and submits a bulk indexing request. The Terraform definition specifies OpenSearch 2.15, single-node t3.small.search, gp3 storage, encryption and HTTPS, plus internal-user fine-grained access control. The dashboard export contains one index pattern, four visualizations and a dashboard. Two Painless fields calculate elapsed minutes from timestamp differences.

## Results by category

| Category | Alerts | MTTD (min) | MTTR (min) | FP share |
|---|---:|---:|---:|---:|
| Brute Force | 388 | 1.72 | 20.22 | 30.41% |
| IAM Credential Abuse | 135 | 5.38 | 19.46 | 64.44% |
| Lateral Movement | 148 | 19.80 | 20.52 | 29.05% |
| Malware | 231 | 5.54 | 19.79 | 27.71% |
| Phishing | 307 | 5.53 | 20.71 | 33.55% |
| Privilege Escalation | 220 | 5.38 | 20.79 | 26.36% |
| Ransomware | 71 | 5.07 | 50.16 | 30.99% |

## Interpretation and proposed remediation

The original findings report proposed IAM automation identity exceptions, streaming network telemetry and SOAR containment. The generator explicitly assigns IAM a higher FP probability (65%), lateral movement a detection delay of 15–25 minutes, and ransomware a resolution delay of 40–60 minutes. Therefore the patterns are by design. Real-world explanations such as CI/CD runner noise, batch flow logs or manual analyst isolation remain hypotheses; no real causal evidence or remediation outcome was supplied. IAM has the highest FP share, but brute force contributes the most FP alerts (118).

For a real deployment, verify automation identities and context before suppressing alerts; assess streaming versus batch latency; and design scoped, approved containment with auditability and rollback. No such changes were executed in this project package.

## Security review

The ingestion script has been sanitized to remove a hardcoded password and specific endpoint, using environment variables instead. The original Terraform wildcard domain policy is retained as historical evidence, not recommended configuration. Rotate any exposed credentials, review Git history, restrict domain access and protect state files before publication or redeployment.

## Scope and reproducibility

Offline analysis was performed on the provided snapshot only. No live OpenSearch access, Terraform apply, or ingestion was performed. The original screenshot and saved objects are included. See [validation](../evidence/validation.md), [configuration notes](../configurations/README.md) and [original repository](https://github.com/Aadith1422/soc-incident-kpi-dashboard).
