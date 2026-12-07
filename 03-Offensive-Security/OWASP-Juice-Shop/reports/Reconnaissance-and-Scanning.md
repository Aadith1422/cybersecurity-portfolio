# Reconnaissance and scanning

## Nmap

April 8, 2026; Nmap 7.94SV; localhost. Report states 65,535 ports scanned and 65,529 closed, but only three open services described (SSH 22, IPP/CUPS 631 and HTTP/Juice Shop 3000). These numbers leave six ports not classified as closed, not necessarily six open. The actual open total cannot be inferred from the written summary alone. Service versions are source observations, not current inventory. Loopback reachability is not proof of internet exposure. Restrict unnecessary services and verify listening interfaces and firewall policy.

## Nikto

Reported one localhost target, Apache 2.4.25 (Debian), 11 issues in approximately four seconds. Seven categories described in the source; four additional issues are not individually documented. Treat scanner output as leads, not proof of exploitability. See the seven-row observations document.

## Wappalyzer

The source describes five technology profiles: four public websites and local Juice Shop (Node.js, Express and Angular). Public website fingerprints are historical observations, not verified current stacks or findings of vulnerabilities. Technology choices inform prioritization: API authorization, safe database access, secure framework configuration, dependency maintenance and origin protection. No public-target exploitation is claimed.
