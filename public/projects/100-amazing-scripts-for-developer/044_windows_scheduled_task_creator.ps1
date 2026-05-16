$taskName  = "MyDevScript"
$scriptPath = "C:\Scripts\my_task.ps1"
$logPath    = "C:\Logs\my_task.log"

$action  = New-ScheduledTaskAction -Execute "PowerShell.exe" `
    -Argument "-NonInteractive -File `"$scriptPath`" >> `"$logPath`" 2>&1"
$trigger = New-ScheduledTaskTrigger -AtStartup
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Hours 1)

Register-ScheduledTask -TaskName $taskName -Action $action `
    -Trigger $trigger -Settings $settings `
    -RunLevel Highest -Force
Write-Host "Task '$taskName' registered."
