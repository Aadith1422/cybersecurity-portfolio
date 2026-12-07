# MITRE ATT&CK mapping

| Technique | Meaning | Relevant upstream rule |
|---|---|---|
| T1087.001 | Local Account Discovery | [Local System Accounts Discovery Attempt - Linux](https://detections.org/detections/sigmahq/sigma/b45e3d6f-42c6-47d8-a478-df6bd6cf534c/) |
| T1069.001 | Permission Groups Discovery: Local Groups | [Local Groups Discovery Attempt - Linux](https://detections.org/detections/sigmahq/sigma/676381a6-15ca-4d73-a9c8-6a22e970b90d/) |

Both are Discovery tactic behaviors. Indexed upstream metadata identifies Linux process-creation telemetry, test status and low severity. These mappings describe the related indexed rules; the exact patch was not retrieved.

A discovery alert is a lead, not proof of compromise. Correlate execution context and other activity.
