# AWS hardening and CSPM

Separate exercises, as documented in the source reports.

## Hardening
| Control | Before | Reported after |
| --- | --- | --- |
| IAM | Administrator access; long-lived keys; MFA absent | Least privilege, unnecessary keys removed, MFA enabled |
| S3 | Public access; insufficient recovery and audit controls | Block Public Access, versioning and access logging |
| EC2 | Public IP, broad SSH, weak metadata posture | Private addressing, restricted SSH, IMDSv2, instance IAM role |
| Network and application | Exposed backend; no WAF | Private backend, ALB and WAF |
| Monitoring | CloudTrail and Config absent | CloudTrail, CloudWatch integration and Config recorder/rules reported |

## CSPM findings
| Finding | Source severity | Before / evidence | Reported remediation |
| --- | --- | --- | --- |
| Public SSH | High | AWS Config restricted-ssh reported noncompliant | Restrict to trusted source; rule reported compliant |
| S3 Block Public Access disabled | High | Bucket protection disabled | Enable Block Public Access; reported enabled |

## Validation limits
Reported changes are not independently retested. Configuration compliance does not establish exploit resistance. Retest the original application authorization, input handling and identity boundaries separately. Azure Secure Score improvement, where reported, is qualitative only.
