# Technical report

## Scope and methodology

The source repository includes eight Markdown reports spanning Juice Shop, DVWA, Nikto, Nmap and Wappalyzer. Browser and Burp Suite testing, manual inspection and automated scanning were used in lab environments. The Wappalyzer study includes public website technology observations, not vulnerability testing of those sites.

## Results

Juice Shop: six scenarios reported; administrative route discovery does not independently prove unauthorized backend access. DVWA: seven weakness scenarios and a reported successful logout-invalidation test. SQLMap reportedly enumerated the DVWA database and two tables (users and guestbook). XSStrike generated 3,072 payloads according to the source, not 3,072 findings. Command injection was reported as Critical in the source, with execution under a web service account; host takeover was not established.

Nikto: one local host, 11 reported scanner issues, seven described categories, about four seconds. Nmap: localhost scan dated April 8, 2026; three services described in text, inconsistent aggregate counts. Wappalyzer: five sites profiled including local Juice Shop, with technology-dependent security considerations.

## Risk and remediation

Prioritize server-side object authorization, parameterized queries, safe DOM rendering, secure session rotation, robust account recovery and authentication throttling. Remove unnecessary service exposure, verify cookie flags and framing policy, and patch web server components. See the findings register for evidence, source ratings and proposed retests.

## Limitations

This is a reconstructed portfolio report, not a fresh penetration test. Source severity ratings are not independently recalculated; no CVSS vector/score was supplied for the Juice Shop scenarios. The source report's administrative route, fixation indicator, missing headers, ETag and robots.txt observations require contextual verification. Remediation was proposed, not demonstrated. All raw tokens, credentials and payloads are excluded from the public copy.
