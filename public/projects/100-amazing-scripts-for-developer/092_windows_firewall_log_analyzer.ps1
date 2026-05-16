$logPath = "C:\Windows\System32\LogFiles\Firewall\pfirewall.log"
$since   = (Get-Date).AddHours(-24)

$entries = Get-Content $logPath -ErrorAction SilentlyContinue |
  Where-Object { $_ -notmatch "^#" } |
  ConvertFrom-Csv -Delimiter " " -Header date,time,action,protocol,src,dst,sport,dport,size,x,y,z,flags,x2,x3,x4,x5

$blocked = $entries | Where-Object { $_.action -eq "DROP" }
Write-Host "=== Top Blocked Source IPs ==="
$blocked | Group-Object src | Sort-Object Count -Desc | Select-Object -First 10 | Format-Table Name,Count -AutoSize
