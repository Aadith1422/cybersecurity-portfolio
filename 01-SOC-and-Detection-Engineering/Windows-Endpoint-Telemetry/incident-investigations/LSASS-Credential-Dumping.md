# Case WIN-02 | LSASS memory investigation

**Primary technique:** T1003.001. Supporting technique: T1218.011.

**Scope:** authorized Atomic Red Team lab simulation. Source report section 5, figures 6–10.

## Investigation
- Event ID 1 reported suspicious rundll32 activity involving a Windows DLL and memory-dump behavior with a PowerShell parent.
- Event ID 11 recorded creation of `lsass-comsvcs.dmp` at 05:00:07.820 UTC by rundll32.exe (PID 2352).
- Correlate process and file events by host, timestamp and matching ProcessGuid; process IDs can be reused. The report states the events were linked; raw event exports are not supplied for independent verification.
- Cleanup output reported re-enabling Microsoft Defender protections. This does not independently prove a particular protection prevented the test under normal conditions or that restoration completed.

## Outcome
Evidence supports a controlled memory-dump simulation and file creation. Contents of the dump, credential extraction and exfiltration were not verified.

## Defensive actions
Investigate unexpected dump behavior, confirm endpoint protection and tamper-protection state, preserve evidence securely, and evaluate LSA protection and Credential Guard as distinct hardening controls. Never publish memory dumps.

[Masked Event 11 screenshot](../screenshots/sysmon-file-create-event-11.png)
