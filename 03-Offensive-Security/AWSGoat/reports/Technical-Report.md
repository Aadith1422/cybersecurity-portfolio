# AWSGoat technical assessment

## Scope
Authorized intentionally vulnerable Terraform-deployed training environment. No production account or tenant compromise is claimed. The Goat assessment, hardening and CSPM reports are distinct exercises; no complete Goat retest is supplied.

## Methodology
Application testing, cloud configuration and identity review, followed by separately documented hardening and posture assessment.

## Findings
| ID | Finding | Reported evidence / cause | Potential impact | Recommended mitigation |
| --- | --- | --- | --- | --- |
| AWS-01 | Reflected XSS | Unencoded reflected input; browser alert reported. | Browser script execution and possible session compromise. | Context-aware output encoding, CSP, input validation. |
| AWS-02 | IDOR | Missing ownership checks; unauthorized password change reported. | Account modification or takeover. | Enforce object-level authorization on every request. |
| AWS-03 | SQL injection | Unsafe query construction; injection testing documented. | Potential database disclosure or modification. | Parameterized queries and least-privilege database access. |
| AWS-04 | SSRF | Unsafe URL handling and local file access reported. | Internal data and runtime credential exposure. | Restrict schemes and destinations; validate redirects and egress. |
| AWS-05 | AWS credential exposure | Runtime credentials exposed; cloud identity confirmed in report. | Unauthorized cloud resource access. | Rotate exposed credentials, use scoped temporary roles and monitor CloudTrail. |
| AWS-06 | DynamoDB over-permission | Broad table access and user data enumeration reported. | Sensitive user data exposure. | Limit actions and resources to application needs; audit data access. |
| AWS-07 | S3 misconfiguration | Accessible sensitive development artifacts reported. | Exposure of keys and configuration. | Remove secrets from storage, restrict IAM and bucket policies, block public access. |
| AWS-08 | SSH exposure | Exposed administrative access and lab server login reported. | Unauthorized host access. | Rotate keys, restrict SSH, prefer managed session access. |
| AWS-09 | IAM over-permission | Excessive policy management rights reported. | Privilege escalation and wider blast radius. | Least privilege, permission boundaries and separation of duties. |
| AWS-10 | IAM privilege escalation | Administrative capability reported in lab. | Potential account-wide compromise. | Restrict policy changes, enforce governance and monitor IAM events. |

## Hardening
| Control | Before | Reported after |
| --- | --- | --- |
| IAM | Administrator access; long-lived keys; MFA absent | Least privilege, unnecessary keys removed, MFA enabled |
| S3 | Public access; insufficient recovery and audit controls | Block Public Access, versioning and access logging |
| EC2 | Public IP, broad SSH, weak metadata posture | Private addressing, restricted SSH, IMDSv2, instance IAM role |
| Network and application | Exposed backend; no WAF | Private backend, ALB and WAF |
| Monitoring | CloudTrail and Config absent | CloudTrail, CloudWatch integration and Config recorder/rules reported |

## CSPM
| Finding | Source severity | Before / evidence | Reported remediation |
| --- | --- | --- | --- |
| Public SSH | High | AWS Config restricted-ssh reported noncompliant | Restrict to trusted source; rule reported compliant |
| S3 Block Public Access disabled | High | Bucket protection disabled | Enable Block Public Access; reported enabled |

## Monitoring
CloudTrail IAM policy and role changes; STS anomalies; S3/DynamoDB data events where enabled; AWS Config noncompliance; WAF logs; VPC Flow Logs and authentication telemetry.

## Limitations
Source reports and selected screenshot crops only; no fresh cloud execution, raw logs, Terraform source or independent retest. Severity is the original overall Critical lab rating, not a newly calculated CVSS score. Individual Goat findings are not assigned new scores. CSPM severities are source labels. No credentials, exploit commands, raw payloads or cloud identifiers are copied. Ten source summary categories include related stages, not ten independent root causes. The source describes administrative capability; full real-world account takeover is not inferred. IMDSv2 is an EC2 control, not a fix for Lambda environment disclosure.

## Source files
- `AWS_GOAT/AWS_Goat_Penetration_Test_Report.md`
- `Security configuration best practices for AWS/AWS/AWS_Cloud_Security_Hardening_Report .md`
- `Security posture assessment/AWS_CSPM_Security_Posture_Assessment.md`
- `Comprehensive vulnerabilities & mitigations report (AWS Goat & Azure Goat)/AWS_Azure_Goat_Comprehensive_Report.md`
- `CSPM/CSPM_Report.md`
- `security configurations and best practices report for AWS and Azure/AWS_Azure_Security_Configurations_Best_Practices_Report.md`
