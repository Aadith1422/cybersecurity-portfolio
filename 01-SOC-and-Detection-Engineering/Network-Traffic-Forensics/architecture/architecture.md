# Investigation architecture

The source report concerns a domain-joined workstation, an internal domain controller and an external HTTP destination. The logical relationships below are reconstructed, not a deployment diagram.

```mermaid
flowchart LR
 W[Workstation] -->|Kerberos authentication| D[Domain controller]
 W -->|Suspicious HTTP POSTs| X[Historical external destination]
 W -->|Routine updates| U[Windows Update infrastructure]
 P[Historical packet capture] --> A[Wireshark]
 A --> B[File type and archive inventory]
 B --> C[Hash reputation and context]
 C --> E[Analyst findings and response plan]
```

Source: original report sections 3–7. The public packet-list screenshot masks the internal source address. No inference of endpoint execution is made from network direction alone.
