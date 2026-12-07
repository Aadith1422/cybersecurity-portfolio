# SigmaHQ Open Source Contribution

**Aadith C H ([@Aadith1422](https://github.com/Aadith1422)) | Merged upstream: 3 November 2026**

## Overview

Contributed improvements to Linux local account and group discovery detections in the SigmaHQ rule repository. The official upstream history records the merge of PR #5843, short commit `26a2c38`, on 3 November 2026. This is an improvement to community-maintained rules, not a claim of sole authorship.

- [Original pull request](https://github.com/SigmaHQ/sigma/pull/5843)
- [Merge commit](https://github.com/SigmaHQ/sigma/commit/26a2c38)
- [Official upstream history](https://github.com/SigmaHQ/sigma/commits)

## Detection engineering context

| Rule | MITRE ATT&CK | Telemetry | Indexed status |
|---|---|---|---|
| Local System Accounts Discovery Attempt - Linux | T1087.001 | Linux process creation | Test / Low |
| Local Groups Discovery Attempt - Linux | T1069.001 | Linux process creation | Test / Low |

These are the relevant indexed upstream rules, not a verified listing of the exact PR diff. Account and group discovery utilities are dual-use; analysts should consider user, parent process and surrounding activity before escalating.

## Documentation

- [Contribution report (PDF)](reports/SigmaHQ-Contribution-Report.pdf)
- [Technical report](reports/Technical-Report.md)
- [Upstream evidence](evidence/pull-request.md)
- [MITRE mapping](evidence/mitre-mapping.md)
- [Validation status and proposed tests](evidence/detection-validation.md)
- [Rule source references and licensing](detection-rules/README.md)

## Evidence scope

The merge is independently verified through upstream history. Direct PR discussion, exact changed lines, reviewer feedback, CI results and original Atomic Red Team output were unavailable during preparation. No upstream YAML or screenshots are reproduced in this package. The resume records Atomic Red Team validation; its logs have not been independently inspected.
