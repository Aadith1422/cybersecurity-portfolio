# Proposed detection logic (not deployed)

These defensive analytics are derived from report section 10; they are not tested Sigma or SIEM rules.

| Analytic | Event | Review logic |
|---|---|---|
| Autorun change | 13 and 1 | Registry value-set in monitored Run/RunOnce locations; correlate creator, parent, target and approved software inventory. |
| Suspicious memory-dump process | 1 | Investigate unexpected rundll32 memory-dump behavior using command-line context and parent process. |
| Unexpected dump file | 11 | Review dump-file creation by unusual processes, especially in user temporary directories; correlate process identifiers and timestamps. |

False-positive review: approved installers, software updates, authorized diagnostic/support work, and lab exercises. Tune with approved baselines rather than broad process-name or SYSTEM allowlists. Validate with fresh authorized telemetry before deployment.
