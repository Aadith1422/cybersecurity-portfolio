# AWSGoat — Cloud Security Assessment, Hardening & CSPM

**Aadith C H | Goat report date: 25 February 2026**

Authorized intentionally vulnerable Terraform-deployed training environment. No production account or tenant compromise is claimed. The Goat assessment, hardening and CSPM reports are distinct exercises; no complete Goat retest is supplied.

## Technologies
Terraform, AWS CLI, Burp Suite, AWS Lambda, DynamoDB, S3, EC2, IAM, CloudTrail, AWS Config, WAF

## Assessment highlights
- 10 documented finding categories; original overall Goat risk rating: Critical.
- 2 separately documented CSPM findings; remediation reported in source.
- Defensive hardening and monitoring recommendations mapped to reported weaknesses.

## Documentation
- [Public PDF report](reports/AWSGoat-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Findings register](findings/findings-register.csv)
- [Goat findings](findings/goat-findings.md)
- [Hardening and CSPM](reports/Hardening-and-CSPM.md)
- [Architecture](architecture/architecture.md)
- [SOC monitoring opportunities](evidence/soc-detection-opportunities.md)
- [Evidence and limitations](evidence/validation.md)

## Selected hardening evidence
![S3 bucket Block all public access shown On (hardening exercise).](screenshots/s3-block-public-access.png)

S3 bucket Block all public access shown On (hardening exercise). See [evidence index](screenshots/EVIDENCE.md).

## Limitations
Source reports and selected screenshot crops only; no fresh cloud execution, raw logs, Terraform source or independent retest. Severity is the original overall Critical lab rating, not a newly calculated CVSS score. Individual Goat findings are not assigned new scores. CSPM severities are source labels. No credentials, exploit commands, raw payloads or cloud identifiers are copied. Ten source summary categories include related stages, not ten independent root causes. The source describes administrative capability; full real-world account takeover is not inferred. IMDSv2 is an EC2 control, not a fix for Lambda environment disclosure.
