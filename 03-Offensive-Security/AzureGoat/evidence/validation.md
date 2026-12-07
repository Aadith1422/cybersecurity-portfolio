# Evidence scope

Source reports and selected screenshot crops only; no fresh cloud execution, raw logs, Terraform source or independent retest. Severity is the original overall Critical lab rating, not a newly calculated CVSS score. Individual Goat findings are not assigned new scores. CSPM severities are source labels. No credentials, exploit commands, raw payloads or cloud identifiers are copied. The eight-row original summary omits IDOR and SSRF; these are separately recorded from the main report. The Owner result is resource-group scoped, not subscription/tenant-wide. Azure CSPM region is unspecified and no numeric Secure Score or independent JIT test is supplied.

## Source files
- `AZURE_GOAT/AZURE_GOAT_report.md`
- `Security configuration best practices for AWS/Azure/Azure_Cloud_Security_Hardening_Report_Final.md`
- `Security posture assessment/Azure/Azure_Cloud_Security_Posture_Assessment.md`
- `Comprehensive vulnerabilities & mitigations report (AWS Goat & Azure Goat)/AWS_Azure_Goat_Comprehensive_Report.md`
- `CSPM/CSPM_Report.md`
- `security configurations and best practices report for AWS and Azure/AWS_Azure_Security_Configurations_Best_Practices_Report.md`

## Retest plan
Validate object authorization and injection protections; confirm secret rotation; check storage and network policies; verify least privilege; test alert delivery with authorized non-sensitive events. Record before/after and negative tests.
