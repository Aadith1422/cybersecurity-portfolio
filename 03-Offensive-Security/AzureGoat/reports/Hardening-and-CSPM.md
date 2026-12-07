# Azure hardening and CSPM

Separate exercises, as documented in the source reports.

## Hardening
| Control | Before | Reported after |
| --- | --- | --- |
| Identity | MFA disabled | MFA enabled |
| Storage | Anonymous access and public container | Anonymous access disabled; private container |
| Network | SSH open to any source | Restricted SSH |
| Monitoring | VM diagnostics disabled | Diagnostics enabled |
| Governance | No policy | Azure Policy assigned |
| Application | WAF detection mode | WAF prevention mode |

## CSPM findings
| Finding | Source severity | Before / evidence | Reported remediation |
| --- | --- | --- | --- |
| Public SSH via NSG | High | Internet-wide management access | Restricted to trusted source |
| Public storage | High | Anonymous read access | Private containers and anonymous access disabled |
| Missing JIT VM access | Medium | Persistent management exposure | JIT access reported enabled |

## Validation limits
Reported changes are not independently retested. Configuration compliance does not establish exploit resistance. Retest the original application authorization, input handling and identity boundaries separately. Azure Secure Score improvement, where reported, is qualitative only.
