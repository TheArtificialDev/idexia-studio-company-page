$snapshot = Get-Process |
  Sort-Object WorkingSet64 -Descending |
  Select-Object -First 30 |
  Select-Object Name, Id,
    @{N='RAM_MB';E={[math]::Round($_.WorkingSet64/1MB,1)}},
    @{N='CPU_s'; E={[math]::Round($_.CPU,1)}},
    StartTime

$out = "ram_snapshot_$(Get-Date -f yyyyMMdd_HHmm).csv"
$snapshot | Export-Csv $out -NoTypeInformation
$snapshot | Format-Table -AutoSize
Write-Host "Saved: $out"
