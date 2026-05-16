$keys = @(
    "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run",
    "HKCU\Software\Microsoft\Windows\CurrentVersion\Run",
    "HKLM\SYSTEM\CurrentControlSet\Services"
)
$outDir = "C:\RegBackups\$(Get-Date -f yyyyMMdd_HHmm)"
New-Item -ItemType Directory -Path $outDir -Force | Out-Null

foreach ($key in $keys) {
    $safe = $key -replace '[\\:]', '_'
    $file = "$outDir\$safe.reg"
    reg export $key $file /y | Out-Null
    Write-Host "Backed up: $key"
}
Write-Host "Done. Saved to $outDir"
