# SOC-INC-006 — File integrity modification

| Field | Value |
|---|---|
| Rule / level | 550 / 553 / 554; 5–7 |
| Classification | Verified benign positive |
| Source report page / figure | 44 / Fig. 44 |

## Evidence and analysis
15 events (11 modifications, 3 additions, 1 deletion); three smoke-test events and twelve development changes. Five file hashes matched Wazuh post-change checksums; Git tree clean.

## Response and recommendation
Correlate with approved Git history and restore trusted files if tampering is confirmed.

## Limitations
Hash matching does not identify the actor; no tampering indicated.

## Screenshot
![Alert evidence](../screenshots/fim-alerts.png)

Source: DevSecOps-Final-Report.pdf, chapter 16. This is a sanitized case summary, not a raw alert export.
