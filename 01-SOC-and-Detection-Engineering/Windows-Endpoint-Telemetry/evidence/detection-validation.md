# Evidence and correlation timeline

Source: Windows Endpoint Investigation Report, 10 September 2026, sections 4–7.

| Reported time | Observation | Evidence |
|---|---|---|
| 04:39:59 | Unrelated SYSTEM inventory query | Fig. 4, Event 1 |
| 04:43:30 | Registry persistence write | Figs. 3–4, Events 13/1 |
| 04:45:36 | Registry cleanup operation | Figs. 4–5, Event 1 and cleanup output |
| Before 05:00:07.820 | Suspicious process invocation | Fig. 7, Event 1 |
| 05:00:07.820 UTC | Dump-file creation | Figs. 8–9, Event 11 |
| Later | Reported Defender restoration | Fig. 10, cleanup output |

Registry screenshot records UTC; other times are reproduced as reported without assuming a timezone conversion. Raw event exports were not supplied. No new lab test was run.

## Background noise
Edge/Windows Update, WMI performance-counter refresh and read-only SYSTEM software inventory activity were reviewed as benign in their observed context. SYSTEM context alone is not a sufficient allowlist criterion.
