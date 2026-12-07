# Azure conceptual architecture and assessment flow

```mermaid
flowchart TD
 A[Authorized lab application] --> B[Application and API security review]
 B --> C[Cloud data and storage access review]
 C --> D[Compute and identity permission review]
 D --> E[Findings and recommended controls]
 F[Separate hardening exercise] --> G[Configuration changes]
 H[Separate CSPM exercise] --> I[Compliance evaluation and remediation]
 G --> J[Defensive validation]
 I --> J
```

This diagram is a reconstructed assessment workflow, not an exact deployed network topology.

Hardened design reported: Application Gateway with WAF in prevention mode, private VM and storage, Log Analytics monitoring.
