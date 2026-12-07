# Web Application Security Assessment — OWASP Juice Shop & DVWA

**Aadith C H | Authorized training labs | April 2026 (Juice Shop and Nmap reports dated April 8)**

Manual and automated web security assessment, authentication and session testing, local network reconnaissance and technology fingerprinting. This portfolio summarizes eight source Markdown reports and preserves the distinction between reported demonstrations, scanner observations and proposed controls.

## Highlights

- Six Juice Shop scenarios: XSS, SQL injection, weak password controls, password recovery, route discovery and IDOR.
- Seven DVWA weakness scenarios and one reported successful logout-invalidation test.
- Nikto reported 11 issues; seven categories described individually.
- Nmap localhost scan and Wappalyzer technology study.
- 21 register entries (6 Juice Shop + 8 DVWA + 7 Nikto); these are not 21 unique confirmed vulnerabilities.

## Documentation

- [Public technical report (PDF)](reports/Web-Application-Security-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Reconnaissance and scanning](reports/Reconnaissance-and-Scanning.md)
- [Assessment architecture](architecture/architecture.md)
- [Findings register (CSV)](findings/findings-register.csv)
- [Juice Shop findings](findings/juice-shop-findings.md) | [DVWA findings](findings/dvwa-findings.md) | [Nikto observations](findings/nikto-observations.md)
- [OWASP mapping](evidence/owasp-mapping.md) | [SOC monitoring](evidence/soc-monitoring.md) | [Retest plan](evidence/remediation-retest.md)
- [Evidence and limitations](evidence/validation.md) | [Source index](evidence/source-index.md)

## Selected evidence

![Juice Shop challenge completion banner, cropped](screenshots/juice-shop-password-strength.png)

![DVWA reflected XSS lab interface](screenshots/dvwa-xss-interface.png)

![DVWA alert dialog](screenshots/dvwa-xss-alert.png)

See [evidence index](screenshots/EVIDENCE.md) for scope. No tokens, challenge flags, recovered credentials, request dumps or exploit scripts are distributed. No production application was assessed; public website fingerprinting is observational only. No fixes or retests are claimed.
