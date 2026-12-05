# Configuration notes (sanitized)

Source: report sections 7 and 8, pp. 12–15.

- Wazuh manager: selected rule IDs at level 3+ forwarded as JSON via a custom Shuffle integration. Rule 100102 was added for CloudTrail IAM alerts. The live webhook is omitted.
- Linux agent: Apache access log collection and syscheck monitoring of webroot, crontab and sudoers.
- Windows: Sysmon and Windows Security event collection; group membership changes and log-clearing telemetry.
- CloudTrail: Wazuh aws-s3 module polls a dedicated log bucket approximately every minute; account and bucket identifiers are omitted.
- AI triage: LLaMA 3.3 70B evaluates alert and threat intelligence context, avoids assuming private IPs are benign or malicious, and distinguishes authorized administration from suspicious behavior.
- SOAR router: Python extracts classification/severity, routing true positives to alert creation and benign false positives to low-priority tracking.
- Containment: dedicated scoped SOAR IAM identity used for the validated policy-detachment action.

These are extracted configuration descriptions, not deployable configuration exports. Add separately reviewed original XML, workflow exports or IAM policies only when available; substitute placeholders for live credentials and endpoints.
