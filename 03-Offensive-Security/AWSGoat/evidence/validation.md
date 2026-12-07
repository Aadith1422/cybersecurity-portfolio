# Evidence scope

Source reports and selected screenshot crops only; no fresh cloud execution, raw logs, Terraform source or independent retest. Severity is the original overall Critical lab rating, not a newly calculated CVSS score. Individual Goat findings are not assigned new scores. CSPM severities are source labels. No credentials, exploit commands, raw payloads or cloud identifiers are copied. Ten source summary categories include related stages, not ten independent root causes. The source describes administrative capability; full real-world account takeover is not inferred. IMDSv2 is an EC2 control, not a fix for Lambda environment disclosure.

## Source files
- `AWS_GOAT/AWS_Goat_Penetration_Test_Report.md`
- `Security configuration best practices for AWS/AWS/AWS_Cloud_Security_Hardening_Report .md`
- `Security posture assessment/AWS_CSPM_Security_Posture_Assessment.md`
- `Comprehensive vulnerabilities & mitigations report (AWS Goat & Azure Goat)/AWS_Azure_Goat_Comprehensive_Report.md`
- `CSPM/CSPM_Report.md`
- `security configurations and best practices report for AWS and Azure/AWS_Azure_Security_Configurations_Best_Practices_Report.md`

## Retest plan
Validate object authorization and injection protections; confirm secret rotation; check storage and network policies; verify least privilege; test alert delivery with authorized non-sensitive events. Record before/after and negative tests.
