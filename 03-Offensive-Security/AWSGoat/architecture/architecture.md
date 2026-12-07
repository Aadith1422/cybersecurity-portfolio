# AWS conceptual architecture and assessment flow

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

Hardened design reported: internet-facing ALB with WAF associated, private EC2 backend; IAM, S3 and monitoring controls.
