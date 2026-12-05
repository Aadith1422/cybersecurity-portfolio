# Detection validation

Source: report section 10 (pp. 18–31) and section 13 (pp. 34–35).

| Scenario | Telemetry / input | Wazuh rule (level) | Verdict / severity | Evidence figures |
|---|---|---|---|---|
| A: SSH invalid-user attempts | Linux sshd | 5710 (5) | TP; Slack Low, TheHive Medium | 10.1–10.4 |
| B: Windows admin-group change | Windows Security 4732/4733 | 60154 (12) | TP; Medium | 10.5–10.9 |
| C: Cron/FIM | Syscheck | 550 | Not evidenced | None |
| D: Routine sudo | Linux sudo | 5402 (3) | FP; Low | 10.10–10.13 |
| E: Synthetic enrichment test | Synthetic alert directly into Shuffle | 100200 (15, synthetic) | TP; High | 10.14–10.17 |
| F: IAM privilege escalation | CloudTrail AttachRolePolicy | 100102 (13) | TP; Critical; policy detached | 10.18–10.29 |

## ATT&CK mappings as documented

- A: T1110.001, T1021.004.
- B: T1484 reported by the source; mapping requires review for local group changes.
- D: Rule mapping T1548.003; activity was benign, not a malicious technique execution.
- E: T1071.001, T1105, T1505.003 (synthetic input, not proof of live technique execution).
- F: T1098, T1078.004 (source mappings; additional AI-produced mappings need review).

## IAM containment evidence sequence

Baseline: two expected attached policies (Fig. 10.18). Controlled policy attachment confirmed (10.19). Wazuh ingestion/correlation observed (10.20–10.24). Shuffle workflow, Slack and TheHive evidence recorded (10.25–10.27). Containment node returned SUCCESS/HTTP 200 (10.28). Final policy inventory matched baseline (10.29).

This validates one scoped response action, not general autonomous remediation. No original screenshots or raw logs are included in this extract.
