# Network Traffic Forensics — Infostealer Exfiltration Analysis

**Aadith C H | SOC / Network Forensics Lab | Original report: 10 September 2025**

## Overview
Manual investigation of a historical packet-capture exercise (`2022-01-07-traffic-analysis-exercise.pcap`) using Wireshark, Linux file utilities and a historical VirusTotal hash lookup. No SIEM or automated triage was used. The source report describes suspicious outbound HTTP POST traffic and a recovered archive consistent with browser-focused information theft.

## Highlights
- Identified a suspicious external HTTP destination and repeated multipart POSTs.
- Documented 10 archive entries, including password, cookie and screenshot artifacts; payment-card entries were empty.
- Characterized a recovered PE32 DLL identified as the legitimate Mozilla NSS library `softokn3.dll` (historical VirusTotal 0/72). Context, not malicious file reputation, was the signal.
- Distinguished routine Kerberos authentication and Windows Update traffic from suspicious communications.
- Mapped six MITRE ATT&CK techniques and proposed containment and hunting actions.

## Investigation flow
```mermaid
flowchart TD
 A[Historical PCAP] --> B[Wireshark protocol analysis]
 B --> C[HTTP transfer review]
 B --> D[Benign Kerberos and update traffic]
 C --> E[Recovered archive inventory]
 C --> F[File type and hash reputation]
 E --> G[Exposure assessment]
 F --> G
 G --> H[IOC catalog and response recommendations]
```

## Evidence
![HTTP POST packet list](screenshots/http-post-evidence.png)

![Historical VirusTotal reputation](screenshots/virustotal-library-reputation.png)

## Documentation
- [Public PDF report](reports/Network-Forensics-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Investigation methodology](incident-investigations/HTTP-Exfiltration.md)
- [Architecture and data flow](architecture/architecture.md)
- [Historical IOC catalog](evidence/ioc-catalog.csv)
- [Evidence scope and limitations](evidence/validation.md)
- [MITRE ATT&CK mapping](evidence/mitre-mapping.md)
- [Response playbook](incident-investigations/response-playbook.md)
- [Screenshot provenance](screenshots/EVIDENCE.md)

## Scope and limitations
This is a report-based portfolio reconstruction, not a fresh packet analysis. The original PCAP and recovered objects were not supplied. The original report describes exfiltration and the possible staging of a legitimate library; it does not establish malware family, initial access, actual use of NSS for decryption, or validity of stolen credentials. No raw capture, DLL, archive, credential values, cookies, or actual desktop screenshot are distributed. Historical indicators are not assertions about current ownership or reputation. Response actions are recommendations, not actions performed.
