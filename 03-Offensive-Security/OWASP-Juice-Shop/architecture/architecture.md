# Assessment workflow

```mermaid
flowchart TD
 A[Authorized local and training targets] --> B[Reconnaissance: Nmap and Wappalyzer]
 A --> C[Web assessment: Burp Suite and browser]
 A --> D[Automated assessment: Nikto, SQLMap, XSStrike]
 B --> E[Evidence review]
 C --> E
 D --> E
 E --> F[Findings and limitations]
 F --> G[Remediation and proposed retests]
```

Conceptual reconstruction, not a single deployed topology. Source reports describe localhost targets on different ports and a separate TryHackMe Juice Shop environment. Do not assume all reports share one container or host.
