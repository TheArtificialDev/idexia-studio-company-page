$services = @("wuauserv", "bits", "cryptsvc")
$log = "C:\Logs\service_restart_$(Get-Date -f 'yyyyMMdd').log"

foreach ($svc in $services) {
    Restart-Service -Name $svc -Force -ErrorAction SilentlyContinue
    $status = (Get-Service $svc).Status
    $line = "$(Get-Date -f 'HH:mm:ss') | $svc | $status"
    Write-Host $line
    Add-Content $log $line
}
