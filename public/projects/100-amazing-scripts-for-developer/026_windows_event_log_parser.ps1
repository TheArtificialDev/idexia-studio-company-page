$hours = 24
$since = (Get-Date).AddHours(-$hours)

Get-WinEvent -FilterHashtable @{
    LogName   = 'System','Application'
    Level     = 1,2  # Critical, Error
    StartTime = $since
} -ErrorAction SilentlyContinue |
Select-Object TimeCreated, Id, LevelDisplayName,
             ProviderName, Message |
Export-Csv "events_$(Get-Date -f yyyyMMdd_HHmm).csv" -NoTypeInformation
Write-Host "Export complete."
