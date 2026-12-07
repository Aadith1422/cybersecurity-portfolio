# Case NF-001 — HTTP exfiltration

## Scope
Historical exercise, original report dated 10 September 2025. Evidence is a supplied investigation report and its embedded figures, not the original capture.

## Analysis
1. Establish host context through normal Kerberos AS and TGS exchanges.
2. Review HTTP requests and isolate repeated multipart POSTs to a common external destination and URI family.
3. The report records seven image-named transfers, a callback-like request and a final archive-associated POST. Do not infer that every image-named object is a screenshot; request/response direction and content need raw-stream validation.
4. The recovered archive inventory contains 10 entries. Passwords, cookies, autofill, Outlook, screenshot and system-information entries are consistent with sensitive-data exposure; both payment-card entries are empty.
5. The second recovered artifact was characterized as a PE32 DLL. The historical VirusTotal screenshot identifies `softokn3.dll`, 0/72 detections, signed/legit tags. This is contextual evidence, not proof of a malicious DLL or executed decryption.
6. Routine Windows Update and Kerberos traffic were assessed as benign in the report.

## Classification
High-priority suspected information-stealer exfiltration in a historical lab exercise. The initial malware executable, initial access, endpoint execution, credential validity and extent of compromise were not verified.

## Evidence and response
See [IOC catalog](../evidence/ioc-catalog.csv), [evidence limitations](../evidence/validation.md), and [response playbook](response-playbook.md). No response actions are claimed as executed.
