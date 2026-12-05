# SOC Incident Metrics & Operational KPI Dashboard

**AWS OpenSearch | Terraform | Python | SOC Analytics**

A security operations analytics lab that generates synthetic incident telemetry, indexes it in AWS OpenSearch and visualizes detection latency, response latency, severity and alert disposition. The original dashboard and independently recomputed dataset results agree.

[Original source repository](https://github.com/Aadith1422/soc-incident-kpi-dashboard) · [Public technical report (PDF)](reports/SOC-KPI-Public-Report.pdf)

## Verified results

| Metric | Result |
|---|---:|
| Synthetic alerts | 1,500 |
| MTTD | 5.896 min |
| MTTR | 21.717 min |
| True positive proportion | 53.73% (806) |
| False positive proportion | 33.00% (495) |
| Benign positive proportion | 13.27% (199) |
| Categories | 7 |

## Architecture

```mermaid
flowchart LR
  A[Python synthetic generator] --> B[CSV snapshot]
  A --> C[OpenSearch bulk API]
  C --> D[soc-incidents index]
  D --> E[Painless calculated fields]
  E --> F[OpenSearch Dashboards]
  B --> G[Offline KPI validation]
```

## Dashboard evidence

![Original dashboard screenshot](screenshots/dashboard_overview.png)

The screenshot documents the original lab dashboard. It is not evidence of a currently running service. The dataset covers alert creation from August 1 to August 30, 2026, though the screenshot uses a one-year dashboard filter.

## Analysis highlights

- IAM Credential Abuse: 87 of 135 alerts (64.44%) labeled false positive, the highest category FP proportion, not the largest absolute count.
- Lateral Movement: average detection delay of 19.80 minutes.
- Ransomware: average response delay of 50.16 minutes; all 71 ransomware records labeled Critical.
- These patterns were seeded in the generator. Proposed real-world causes and remediation are illustrative hypotheses, not verified production incidents.

## Documentation and reproducibility

| Resource | Description |
|---|---|
| [Technical report](reports/Technical-Report.md) | Findings, architecture and limitations |
| [Public report (PDF)](reports/SOC-KPI-Public-Report.pdf) | Recruiter-friendly summary |
| [Architecture](architecture/architecture.md) | Data flow and index design |
| [Validation methodology](evidence/validation.md) | KPI definitions and reproducible checks |
| [Computed results](evidence/kpi-validation.json) | Offline validation output |
| [Offline analyzer](scripts/analyze_kpis.py) | Standard-library Python analysis |
| [Synthetic dataset](data/sample_soc_telemetry.csv) | Original 1,500 records |
| [Generator](data/generate_and_ingest.py) | Original logic with credentials externalized |
| [Dashboard export](exports/dashboard.ndjson) | Original saved objects |
| [Terraform reference](infra/main.tf) | Historical configuration; do not deploy unchanged |
| [Security notes](configurations/README.md) | Exposure and deployment cautions |

Run locally without AWS access:

```bash
python3 scripts/analyze_kpis.py
```

## Scope and limitations

This is a synthetic lab, not production SOC telemetry. MTTR is defined here as detected-to-resolved time, not a separately measured response-start timestamp. The reported false-positive rate is the proportion of alerts labeled FP, not FP/(FP+TN). No live deployment, remediation, or cloud ingestion was performed during this portfolio preparation. The original ingestion code contained a hardcoded password; it and the endpoint have been removed in this copy. Rotate the exposed credential and review original repository history before publication. The original infrastructure definition has a permissive access policy and is retained for historical reference only.
