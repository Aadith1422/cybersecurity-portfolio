# AzureGoat technical assessment

## Scope
Authorized intentionally vulnerable Terraform-deployed training environment. No production account or tenant compromise is claimed. The Goat assessment, hardening and CSPM reports are distinct exercises; no complete Goat retest is supplied.

## Methodology
Application testing, cloud configuration and identity review, followed by separately documented hardening and posture assessment.

## Findings
| ID | Finding | Reported evidence / cause | Potential impact | Recommended mitigation |
| --- | --- | --- | --- | --- |
| AZ-01 | Public Blob Storage exposure | Development container allowed public list/read access. | Sensitive file exposure. | Disable anonymous access and restrict storage network access. |
| AZ-02 | Sensitive data exposure | Configuration and secret artifacts were accessible. | Unauthorized access to cloud services. | Remove secrets from storage and use Key Vault. |
| AZ-03 | SSH private key exposure | Private key stored in accessible container. | Potential server compromise. | Rotate keys and enforce secure key storage. |
| AZ-04 | Virtual machine SSH exposure | Open SSH and exposed key reported; VM access documented. | Unauthorized remote access. | Restrict NSG rules; use Bastion or JIT and secure authentication. |
| AZ-05 | Managed identity over-permission | Excessive identity permissions reported. | Unauthorized resource operations. | Scope managed identities to necessary actions and resources. |
| AZ-06 | RBAC misconfiguration | Excessive Contributor/Owner relationships reported. | Privileged resource modification. | Review role assignments, limit scope, separate duties. |
| AZ-07 | Azure Automation abuse | Insufficient restriction on runbook management reported. | Unauthorized automation execution. | Limit runbook editing and execution; monitor changes. |
| AZ-08 | Privilege escalation | Owner capability within lab resource group reported. | Resource-group administrative compromise. | Use least privilege, PIM where appropriate and monitor role assignment changes. |
| AZ-09 | IDOR | Broken object authorization and unauthorized account modification documented. | Application account compromise. | Enforce ownership and authorization server-side. |
| AZ-10 | SSRF | Local configuration and service credential exposure documented. | Sensitive data disclosure and cloud resource access. | Validate destinations and protocols, restrict egress, protect service credentials. |

## Hardening
| Control | Before | Reported after |
| --- | --- | --- |
| Identity | MFA disabled | MFA enabled |
| Storage | Anonymous access and public container | Anonymous access disabled; private container |
| Network | SSH open to any source | Restricted SSH |
| Monitoring | VM diagnostics disabled | Diagnostics enabled |
| Governance | No policy | Azure Policy assigned |
| Application | WAF detection mode | WAF prevention mode |

## CSPM
| Finding | Source severity | Before / evidence | Reported remediation |
| --- | --- | --- | --- |
| Public SSH via NSG | High | Internet-wide management access | Restricted to trusted source |
| Public storage | High | Anonymous read access | Private containers and anonymous access disabled |
| Missing JIT VM access | Medium | Persistent management exposure | JIT access reported enabled |

## Monitoring
Azure Activity Log role assignment and runbook changes; storage diagnostic logs; Entra sign-in logs where applicable; Defender for Cloud alerts; WAF and NSG telemetry where configured.

## Limitations
Source reports and selected screenshot crops only; no fresh cloud execution, raw logs, Terraform source or independent retest. Severity is the original overall Critical lab rating, not a newly calculated CVSS score. Individual Goat findings are not assigned new scores. CSPM severities are source labels. No credentials, exploit commands, raw payloads or cloud identifiers are copied. The eight-row original summary omits IDOR and SSRF; these are separately recorded from the main report. The Owner result is resource-group scoped, not subscription/tenant-wide. Azure CSPM region is unspecified and no numeric Secure Score or independent JIT test is supplied.

## Source files
- `AZURE_GOAT/AZURE_GOAT_report.md`
- `Security configuration best practices for AWS/Azure/Azure_Cloud_Security_Hardening_Report_Final.md`
- `Security posture assessment/Azure/Azure_Cloud_Security_Posture_Assessment.md`
- `Comprehensive vulnerabilities & mitigations report (AWS Goat & Azure Goat)/AWS_Azure_Goat_Comprehensive_Report.md`
- `CSPM/CSPM_Report.md`
- `security configurations and best practices report for AWS and Azure/AWS_Azure_Security_Configurations_Best_Practices_Report.md`
