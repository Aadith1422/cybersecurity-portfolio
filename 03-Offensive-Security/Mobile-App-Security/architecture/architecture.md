# Assessment workflow

```mermaid
flowchart TD
 A[Authorized training applications] --> B[Android APK static inspection]
 A --> C[iOS IPA static inspection]
 B --> D[Manifest, resources, decompiled code]
 B --> E[Android emulator runtime testing]
 E --> F[ADB, Frida, Burp Suite]
 C --> G[Binary strings, Ghidra, plist review]
 D --> H[Findings and evidence]
 F --> H
 G --> H
 H --> I[Remediation and retest recommendations]
```

Conceptual reconstruction, not a deployed service architecture. iOS was static-only. Android runtime demonstrations were conducted in the emulator lab.
