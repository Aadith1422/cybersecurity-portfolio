# Recommended incident response

For an equivalent confirmed incident on an authorized network:

1. Preserve original evidence securely, document hashes, timestamps and chain of custody; restrict access to sensitive artifacts.
2. Correlate network findings with endpoint and authentication telemetry. Determine affected hosts and accounts; check whether the observed historical destination is relevant to current activity.
3. With approval, isolate affected systems, reset exposed credentials from clean devices, revoke sessions and investigate suspicious account activity.
4. Review egress controls and use validated indicators for targeted blocking or hunting. Do not block legitimate NSS libraries solely by hash.
5. Investigate initial access using endpoint records, email and download history. Remediate or rebuild as warranted, then verify normal behavior.
6. Document lessons learned and detection gaps. Review data-handling and privacy requirements before evidence sharing.

These are recommendations, not executed actions. Source: original report section 11, with added evidence-handling safeguards.
