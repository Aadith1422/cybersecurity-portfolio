# Validation and limitations

- 21 register entries comprise six Juice Shop scenarios, eight DVWA tests (one passed), and seven Nikto observations. Overlap exists; not a count of unique vulnerabilities.
- Original reports are self-reported evidence; no independent lab replay, scanner rerun or CVSS recalculation was performed.
- Juice Shop administrative route discovery does not prove backend authorization failure; the password-strength banner only supports that specific challenge.
- Session ID nonrotation suggests fixation risk but does not prove attacker-controlled fixation. Small brute-force tests do not prove rate limits are universally absent.
- Nikto reported 11 issues but details seven. Missing X-Frame-Options alone does not prove clickjacking if effective CSP is present; robots.txt and ETag findings need context.
- Nmap aggregate port counts conflict with the three described open services; no internet exposure is inferred from loopback scanning.
- Original 2025 OWASP labels include 2021 numbering; corrected using official 2025 reference.
- Wappalyzer website fingerprints are not current verified stacks. No public-site vulnerability claims are made.
- Raw screenshots with tokens, passwords, personal UI data, challenge flags and exploit payloads were excluded. Three evidence crops are included; original files remain private.
