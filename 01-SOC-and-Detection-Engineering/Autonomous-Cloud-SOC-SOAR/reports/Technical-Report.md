# Autonomous Cloud SOC — Technical Report (sanitized extraction)

Original report: *SOC Architecture Project Report — Updated*, 36 pages, August 15, 2026; updated September 2, 2026.

This is a condensed, publication-oriented extraction of the original lab report. Original screenshots and full source configurations are not included. Page references identify the original private report, not attached files.

## 1. Executive summary (p. 2)

The lab combines endpoint and AWS control-plane monitoring, centralized detection, threat intelligence, AI-assisted triage, incident tracking and automated cloud containment. Five scenarios were evidenced: SSH authentication attempts, Windows administrator-group change, benign sudo activity, synthetic multi-vector enrichment, and IAM privilege escalation. Cron/FIM persistence was not evidenced.

## 2. SOC architecture and tools (pp. 4–8)

Four EC2 instances ran within an isolated AWS VPC. Two active Wazuh agents collected telemetry from Linux and Windows endpoints. AWS CloudTrail events were ingested from S3 via the Wazuh aws-s3 module. Shuffle orchestrated enrichment using AbuseIPDB, VirusTotal and URLScan.io, Groq LLaMA triage, TheHive case creation, Slack notifications and a scoped IAM containment action. See [architecture](../architecture/architecture.md).

## 3. Network security (pp. 9–11)

The environment used purpose-scoped AWS Security Groups. Administrative access was restricted to a single administrator source address, and endpoint/SIEM traffic was constrained to the lab network. The topology included public/private subnets, internet and NAT gateways. The report describes internal lab access; this is not a production network security certification.

## 4. Configuration and log integration (pp. 12–15)

Wazuh forwarded selected rule IDs as JSON to Shuffle using its manager integration. Linux monitoring included Apache access logs, authentication/sudo telemetry and real-time webroot integrity monitoring, plus periodic monitoring of crontab and sudoers. Windows telemetry included Sysmon and Security event logs. CloudTrail was polled approximately every 60 seconds; custom rule 100102 was added to the forwarding list. Python nodes parsed AI output and executed the scoped cloud response. See [configuration notes](../configurations/README.md).

## 5. SOAR workflow (pp. 16–17)

The workflow normalized input, enriched observables, obtained AI classification and severity, and routed results to TheHive and Slack. The pre-Scenario F dashboard snapshot documented 182 cases and 24 TP alerts; these are dashboard counts, not a labeled evaluation dataset or an accuracy calculation.

## 6. Scenario validation (pp. 18–31)

### A — SSH credential access
Rule 5710, level 5, fired on invalid-user authentication attempts. The sampled run did not recover valid passwords. The event was correctly classified TP, but Slack reported low severity and TheHive medium. Original mapping: T1110.001 and T1021.004.

### B — Windows administrator-group change
Rule 60154, level 12, detected local administrator-group changes associated with Windows events 4732/4733. AI classified it TP/Medium in both destinations. The report records T1484 as its observed mapping; that mapping should be reviewed before reuse. A log-clearing step was included in the test, but no independent downstream artifact for rule 63103 was captured.

### C — Linux cron/FIM persistence
Rule 550 was configured for file-integrity monitoring, but no execution/detection/case evidence was captured. Excluded from validated results.

### D — Benign administrative action
Rule 5402, level 3, detected a routine sudo status check. AI classified it FP/Low, and TheHive tracked the activity without escalation. This validates one benign baseline, not a global false-positive rate.

### E — Synthetic multi-vector enrichment test
A synthetic rule 100200 alert (level 15) was submitted directly to Shuffle to exercise the three threat intelligence integrations. Public test indicators returned enrichment results, and triage produced TP/High. The report maps T1071.001, T1105 and T1505.003. This does not establish that actual malware activity occurred or that Wazuh independently detected C2 traffic.

### F — AWS IAM privilege escalation and containment
A controlled IAM administrative-policy attachment generated CloudTrail AttachRolePolicy telemetry. Wazuh custom rule 100102 (level 13) detected the event. Shuffle routed the TP/Critical result through its scoped Boto3 IAM containment node; the detach_role_policy action reported SUCCESS/HTTP 200. Post-containment verification confirmed restoration of the two original policies without manual containment. TheHive captured the critical alert; Slack received the notification but exposed unstructured model output. Original primary mapping: T1098 and T1078.004. Additional AI-generated mappings in the report are not treated as independently validated.

See [detection validation](../evidence/detection-validation.md) for the comparison table and [evidence index](../screenshots/README.md) for figure references.

## 7. Issues and resolutions (pp. 32–33)

| Issue | Status |
|---|---|
| Private IPs and empty hashes caused enrichment API errors | Defensive normalization and rule allowlisting added; regression tests recommended |
| Severity differed between Slack and TheHive for scenario A | Open |
| AI assigned Medium to a level-12 administrator-group change | Open; severity calibration recommended |
| No distinct log-clearing alert evidence | Unverified; dedicated follow-up needed |
| Cron/FIM persistence | Not evidenced |
| CloudTrail AI output formatting in Slack | Open; stricter parsing/formatting recommended |

## 8. Findings and recommendations (pp. 34–35)

Four TP scenarios and one benign FP scenario demonstrated expected triage outcomes in this test set. CloudTrail ingestion and IAM policy detachment were validated. The synthetic scenario tested downstream orchestration separately from host detection. Expand coverage with VPC Flow Logs, GuardDuty and endpoint response, standardize severity, validate structured AI outputs, benchmark on labeled cases, and use human approval for broader or destructive actions. These are recommendations, not completed implementations.

No measured 15-minute-to-2-minute response-time comparison was documented in the report; the approximately 60-second polling interval is not an end-to-end MTTR measurement.

## 9. Publication note

The original contains infrastructure identifiers, a webhook URL, AWS access-key identifiers and screenshot-level sensitive information. Keep it private until reviewed and irreversibly redacted. This extraction deliberately omits those values, operational screenshots and attack execution commands. It does not reproduce the complete 36-page source.
