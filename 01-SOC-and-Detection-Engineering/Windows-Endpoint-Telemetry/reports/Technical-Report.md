# Windows Endpoint Investigation — public technical documentation

Prepared from Aadith C H's original Windows Endpoint Investigation Report (10 September 2026), sections 1–10. This is a sanitized extraction, not an independent retest.

## Objective and environment
Reconstruct registry persistence and LSASS memory-dump behavior from native Windows Sysmon telemetry on an authorized AWS EC2 Windows host. Atomic Red Team supplied controlled test activity; investigation used PowerShell and Event Viewer only.

## Investigation method
Establish a normal process baseline. Filter the Sysmon Operational log by event type and suspicious behavior. Review parent-child relationships, user context, timestamps and process identifiers; correlate registry and file events with the generating process. Compare suspicious activity against normal updates, WMI and read-only software inventory.

## Findings
Registry persistence: Event 13 showed reg.exe setting a Run-key value (legacy tag T1060); Event 1 recorded the associated process and later removal operation about two minutes later. The benign SYSTEM inventory query was distinguished by read-only behavior and context.

LSASS memory: Event 1 documented suspicious rundll32 memory-dump behavior with PowerShell parent; Event 11 showed the resulting dump-file creation. The original report links both events; raw logs were not supplied to verify the exact ProcessGuid match independently. Cleanup output reported Defender re-enablement; protection efficacy and final settings were not independently verified.

## Results and limitations
Two authorized scenarios, three event types, four ATT&CK mappings. No SIEM/EDR alerting or new production detection rules were deployed in this investigation. No credential extraction, exfiltration or real compromise established. Registry removal was corroborated by process evidence, not an independent post-cleanup registry snapshot. No raw EVTX or configuration XML supplied.

## Recommendations
Monitor Run key changes, suspicious process arguments and unusual dump-file creation. Correlate events by host and ProcessGuid. Verify Defender/tamper protection, assess LSA protection and Credential Guard separately, baseline autoruns and repeat authorized telemetry checks after configuration changes. Treat diagnostic tools and administrative activity as context-dependent, not automatically benign.

## Supporting files
See the two case reports, evidence timeline, detection recommendations and masked original screenshots linked in the project README.
