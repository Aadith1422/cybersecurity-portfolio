# False-positive and investigation considerations

| Detection | Potential benign activity | Investigation / tuning |
|---|---|---|
| Web reconnaissance | Authorized scanners, monitoring, application tests | Review URLs, client IP if reliable, user agent and successful responses; baseline probe counts |
| LSASS pattern | Authorized testing, debugging, incident response | Check process lineage, actual target, user, authorization and corroborating process-access telemetry |
| Registry persistence | Updaters, OneDrive, agents, installers | Review writer, value, referenced binary and signature; allow-list known pairs after baselining |
| Brute force | Mistyped or stale passwords | Review source, account, failure reason and later logon events |
| Password spray | NAT/VPN aggregation, scanners | Review distinct accounts, source context, logon type and corroborating evidence |

Escalation requires contextual evidence. Suggested future controls are not implemented responses.
