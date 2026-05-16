$root = "C:\"
$report = "disk_usage_$(Get-Date -f yyyyMMdd).csv"

Get-ChildItem $root -Directory -ErrorAction SilentlyContinue |
  ForEach-Object {
    $size = (Get-ChildItem $_.FullName -Recurse -File -ErrorAction SilentlyContinue |
             Measure-Object Length -Sum).Sum
    [PSCustomObject]@{ Folder=$_.FullName; SizeMB=[math]::Round($size/1MB,1) }
  } |
  Sort-Object SizeMB -Descending |
  Select-Object -First 10 |
  Tee-Object -Variable rows

$rows | Export-Csv $report -NoTypeInformation
Write-Host "Saved to $report"
