# Network Traffic Forensics — Technical Report

**Original report:** Network Traffic Forensics Report, Aadith C H, 10 September 2025, seven pages. This is a sanitized reconstruction for portfolio use.

## Executive summary
The historical PCAP exercise describes repeated outbound HTTP POST traffic to a common external destination. Archive inventory and file reputation analysis support suspected browser-focused information theft. Two recovered artifacts were described: a carved archive and a PE32 DLL identified by VirusTotal as a legitimate Mozilla NSS library. The report's evidence does not independently prove that the library was used for decryption or that the initial malicious executable was captured.

## Methodology and observations
Wireshark HTTP and Kerberos inspection established network context. The report describes a final multipart POST with Content-Length 379629 and a TCP stream reassembly of 380087 bytes. A recovered object of approximately 379 kB was recorded; these numbers have different scopes. The archive listing contains 10 files, with 117 extra bytes reported during inspection. This is consistent with the report's explanation of a carving artifact, but cannot be checked without the original file.

## Data exposure
The listed categories include Chrome and Edge autofill and cookies, saved passwords, Outlook and system data, and a screenshot. Both payment-card entries were empty. File names and sizes are evidence of an inventory, not proof of usable credentials or active sessions. No sensitive file contents are reproduced.

## Recovered DLL
The source records a PE32 DLL and historical VirusTotal 0/72, identified as `softokn3.dll`. The signed/legit classification and suspicious transfer context should be considered separately. Do not treat this hash as a malware signature. No independent digital signature verification, current reputation lookup, or execution analysis was performed for this portfolio.

## Benign traffic
Kerberos domain authentication and Windows Update traffic were reviewed as unrelated background activity, according to the source report.

## Findings and next steps
Investigate equivalent incidents through network/endpoint correlation, approved isolation, credential resets and session revocation, and targeted egress review. The initial access mechanism, malware family, data validity and endpoint execution remain unverified. See the [case report](../incident-investigations/HTTP-Exfiltration.md), [evidence limitations](../evidence/validation.md), [IOC catalog](../evidence/ioc-catalog.csv), [MITRE mapping](../evidence/mitre-mapping.md) and [response playbook](../incident-investigations/response-playbook.md).
