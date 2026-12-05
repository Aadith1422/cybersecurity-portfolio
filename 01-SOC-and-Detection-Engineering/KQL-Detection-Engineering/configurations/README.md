# Reproduction notes

The original [reproduction instructions](../documentation/reproduce.md) cover creating the registry and SecurityEvent tables and importing their CSVs. Paths in the copied original docs refer to the original repository layout; here `detections/` is named `detection-rules/`.

For the process dataset, create a SysmonEvents table with schema matching the CSV header (TimeCreated datetime, EventID int, Computer string, Image string, CommandLine string, ParentImage string, ParentCommandLine string, User string, ProcessId int). This is a suggested setup addition inferred from the supplied CSV, not an exported live configuration.

Use the Microsoft Log Analytics demo workspace for AppRequests. The demo data may change over time. Run the original queries in their corresponding environments; execute authentication Query A and B separately. Compare with the offline validation notes. No cluster URLs or credentials are included.
