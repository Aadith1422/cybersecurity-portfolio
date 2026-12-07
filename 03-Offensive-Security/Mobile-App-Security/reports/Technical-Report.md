# Technical report — Mobile Application Security

## Scope and methodology
Seven deliberately vulnerable or demonstration targets across three source archives. Android static analysis used manifest/resource review, decompilation and code inspection; dynamic testing used an isolated rooted emulator and proxy/instrumentation tooling. iOS was static-only.

## Findings
47 source-table entries: DIVA 8, InsecureBankv2 12, AndroGoat 7, InsecureShop 10, DVIA-v2 10. Two additional runtime demonstrations are reported separately. See [register](../findings/findings-register.csv) and detailed reports linked in the [README](../README.md).

## Risk and remediation
Prioritize credential removal, server-side authorization, least-privilege IPC, secure storage and transport validation. Validate release signing and configuration. Review cryptographic design and platform security settings. See [retest plan](../evidence/remediation-retest.md).

## Limitations
No original APK/IPA or executable test artifacts were supplied; no new device tests were run. Source ratings are inconsistent in places and not independently scored. Selected Android screenshots support environment/manifest review rather than all runtime outcomes. Remediation is proposed, not verified. See [validation](../evidence/validation.md).
