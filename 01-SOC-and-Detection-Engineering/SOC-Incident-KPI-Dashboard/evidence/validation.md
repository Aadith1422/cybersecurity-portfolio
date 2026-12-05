# Offline KPI validation

Source: `data/sample_soc_telemetry.csv` (original repository snapshot). 1,500 unique alert IDs; no missing values; creation dates 2026-08-01 00:01:00 through 2026-08-30 23:23:00. Timestamp ordering and duplicate IDs are checked by the added offline analyzer.

- MTTD = mean of (detected - created), in minutes.
- MTTR = mean of (resolved - detected), in minutes.
- Alert false-positive proportion = FP-labeled alerts / total alerts; this is not a classifier FPR with true negatives.

Run `python3 scripts/analyze_kpis.py` from the project directory. Expected results are in [kpi-validation.json](kpi-validation.json). This independent calculation reproduces the dashboard's displayed values to its reported precision. No fresh cloud queries were run.

| Disposition | Count | Share |
|---|---:|---:|
| True Positive | 806 | 53.73% |
| False Positive | 495 | 33.00% |
| Benign Positive | 199 | 13.27% |

| Severity | Count |
|---|---:|
| Critical | 294 |
| High | 424 |
| Medium | 565 |
| Low | 217 |
