# Architecture and data flow

```mermaid
flowchart TD
  A[Python generator: 1500 synthetic events] --> B[CSV snapshot]
  A --> C[Bulk API over HTTPS]
  C --> D[AWS OpenSearch 2.15: soc-incidents]
  D --> E[Explicit date and keyword mappings]
  E --> F[Painless fields: MTTD and MTTR]
  F --> G[Four-panel OpenSearch dashboard]
  B --> H[Offline Python KPI validation]
```

The original Terraform defines a single t3.small.search node, 10 GB gp3 EBS, at-rest and node-to-node encryption, HTTPS/TLS policy and fine-grained access control with an internal user database. It uses a wildcard domain access policy; this is not a hardened deployment. See [security notes](../configurations/README.md).

The index maps alert ID, category, disposition and severity as keywords, and creation, detection and resolution times as dates. Saved objects contain one index pattern, four visualizations and one dashboard. Painless scripted fields subtract timestamps in milliseconds and divide by 60,000. They return zero when a required field is missing; this can bias averages in other datasets. All supplied records have the required timestamps.
