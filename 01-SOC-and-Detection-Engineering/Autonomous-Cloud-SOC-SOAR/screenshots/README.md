# Evidence index and publication checklist

Original source: *SOC Architecture Project Report — Updated*, p. 36. The following is an index of private source figures, not a claim that screenshots are included here.

| Original figure | Evidence |
|---|---|
| 3.0 | End-to-end architecture |
| 3.1–3.3 | EC2 inventory, VPC map, active Wazuh agents |
| 6.1–6.5 | Network security groups |
| 7.1, 7.4–7.8 | Wazuh integration, CloudTrail ingestion, AI triage, branching, containment |
| 9.1–9.3 | Shuffle workflow, TheHive dashboard, Slack overview |
| 10.1–10.4 | SSH detection and downstream triage |
| 10.5–10.9 | Windows administrator-group investigation |
| 10.10–10.13 | Benign sudo triage |
| 10.14–10.17 | Synthetic enrichment validation |
| 10.18–10.29 | IAM baseline, detection, containment and verification |

## Before publication

- Remove webhook URLs (including the one on p. 12) and rotate any still-active exposed webhook.
- Mask AWS account IDs, resource identifiers, access-key identifiers (including p. 27), public administrator IP and any sensitive internal addressing.
- Review screenshots for passwords, authorization headers, tokens, account details, private URLs and terminal output; p. 20 includes a lab account password in a command screenshot.
- Check pages 13–14 for API/node configuration, and pp. 24–30 for workflow payloads, cloud identifiers and notification contents.
- Irreversibly redact source PDF text and embedded images; verify by rendering and extracting text. Do not rely on overlay rectangles or Gitleaks alone.
- Keep the original report outside the repository or in an ignored private folder. Add only reviewed, sanitized evidence.
