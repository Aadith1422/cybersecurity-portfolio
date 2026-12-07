# Mobile Application Security | Android & iOS

**Aadith C H — authorized training-app assessments**

A consolidated portfolio of three source repositories, covering APK/IPA inspection, mobile reverse engineering, Android runtime testing and defensive remediation. All results below are report-derived, not newly executed tests.

| Target | Assessment | Entries |
|---|---|---:|
| DIVA | Static APK analysis and separate rebuild/signing workflow | 8 |
| InsecureBankv2 | Static code and manifest review | 12 |
| AndroGoat | Manifest and deep-link review | 7 |
| InsecureShop | Combined static and dynamic testing | 10 |
| DVIA-v2 | iOS static binary analysis | 10 |
| UnCrackable Level 1 | Root-control runtime demonstration | — |
| HTTP Toolkit Pinning Demo | TLS pinning runtime demonstration | — |

47 finding entries across five tables; overlapping classes are not unique vulnerabilities. The two demonstrations are separate. No iOS runtime or backend assessment is claimed.

## Documentation
- [Public technical PDF](reports/Mobile-App-Security-Public-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Android static analysis](reports/Android-Static-Analysis.md)
- [Android dynamic analysis](reports/Android-Dynamic-Analysis.md)
- [iOS static analysis](reports/iOS-Static-Analysis.md)
- [Architecture](architecture/architecture.md)
- [Findings register (CSV)](findings/findings-register.csv)
- [Remediation and retest plan](evidence/remediation-retest.md)
- [Evidence scope and discrepancies](evidence/validation.md)
- [Source inventory](evidence/source-index.md)
- [Selected original screenshots](screenshots/EVIDENCE.md)

## Skills demonstrated
APK/IPA inspection, permissions and IPC review, storage and cryptography assessment, TLS analysis, runtime instrumentation, evidence-based reporting and secure design recommendations.

## Evidence preview
![Android emulator](screenshots/android-emulator.png)

![Android permission review](screenshots/insecurebank-permissions.png)

This public summary excludes raw credentials, exploit scripts, original APK/IPA binaries and unreviewed source archives. Remediation remains proposed unless explicitly documented as performed.
