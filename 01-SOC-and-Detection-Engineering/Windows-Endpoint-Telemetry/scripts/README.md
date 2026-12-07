# Read-only event collection example

The original report used Get-WinEvent and Event Viewer; the exact investigation scripts were not supplied. The following newly written example retrieves recent records without changing system state. It has not been executed against the lab.

```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Sysmon/Operational'
    Id = 1, 11, 13
    StartTime = (Get-Date).AddHours(-2)
} -MaxEvents 200 | Select-Object TimeCreated, Id, RecordId, ProviderName
```

Inspect event details locally and retain raw evidence securely. Do not publish raw messages or dump files without review.
