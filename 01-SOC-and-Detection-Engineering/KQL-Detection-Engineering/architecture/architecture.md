# Logical lab architecture

```mermaid
flowchart TD
  A[Microsoft demo AppRequests] --> B[Log Analytics demo workspace]
  C[Simulated Sysmon CSVs] --> E[Azure Data Explorer - SecurityLab]
  D[Simulated Windows Security CSV] --> E
  B --> F[KQL detection queries]
  E --> F
  F --> G[Validate results and tune thresholds]
  G --> H[MITRE ATT&CK mapping]
  G --> I[SOC investigation and response guidance]
```

AppRequests is queried in the demo workspace; Windows CSVs are ingested into the free ADX SecurityLab database. There is no production alerting or response pipeline.
