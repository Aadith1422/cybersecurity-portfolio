# AzureGoat — Cloud Security Assessment, Hardening & CSPM

**Aadith C H | Goat report date: 26 February 2026**

Authorized intentionally vulnerable Terraform-deployed training environment. No production account or tenant compromise is claimed. The Goat assessment, hardening and CSPM reports are distinct exercises; no complete Goat retest is supplied.

## Technologies
Terraform, Azure CLI, Burp Suite, Blob Storage, Cosmos DB, Azure VM, Managed Identity, RBAC, Azure Automation, Defender for Cloud, Azure Policy, WAF

## Assessment highlights
- 10 documented finding categories; original overall Goat risk rating: Critical.
- 3 separately documented CSPM findings; remediation reported in source.
- Defensive hardening and monitoring recommendations mapped to reported weaknesses.

## Documentation
- [Public PDF report](reports/AzureGoat-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Findings register](findings/findings-register.csv)
- [Goat findings](findings/goat-findings.md)
- [Hardening and CSPM](reports/Hardening-and-CSPM.md)
- [Architecture](architecture/architecture.md)
- [SOC monitoring opportunities](evidence/soc-detection-opportunities.md)
- [Evidence and limitations](evidence/validation.md)

## Selected hardening evidence
![WAF policy enabled, Prevention mode and one association (hardening exercise).](screenshots/waf-prevention-mode.png)

WAF policy enabled, Prevention mode and one association (hardening exercise). See [evidence index](screenshots/EVIDENCE.md).

## Limitations
Source reports and selected screenshot crops only; no fresh cloud execution, raw logs, Terraform source or independent retest. Severity is the original overall Critical lab rating, not a newly calculated CVSS score. Individual Goat findings are not assigned new scores. CSPM severities are source labels. No credentials, exploit commands, raw payloads or cloud identifiers are copied. The eight-row original summary omits IDOR and SSRF; these are separately recorded from the main report. The Owner result is resource-group scoped, not subscription/tenant-wide. Azure CSPM region is unspecified and no numeric Secure Score or independent JIT test is supplied.
