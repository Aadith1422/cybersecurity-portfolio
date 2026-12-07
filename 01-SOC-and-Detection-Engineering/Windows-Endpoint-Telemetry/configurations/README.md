# Telemetry configuration

Sysmon was already installed and configured to capture Event IDs 1, 11 and 13. The channel used was `Microsoft-Windows-Sysmon/Operational`. The original XML, Sysmon version and full Windows audit configuration were not supplied. Do not treat this summary as an exported configuration.

Preserve process identifiers, ProcessGuid, parent image, command-line context, UTC timestamps, user context, registry targets and file names when collecting evidence. Avoid exposing credentials or sensitive command arguments in public exports.
