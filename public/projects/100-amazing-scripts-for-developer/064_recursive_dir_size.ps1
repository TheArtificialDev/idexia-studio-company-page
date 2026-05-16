$root = if ($args[0]) { $args[0] } else { Get-Location }

Get-ChildItem $root -Directory |
  ForEach-Object {
    $size = (Get-ChildItem $_.FullName -Recurse -File -ErrorAction SilentlyContinue |
             Measure-Object Length -Sum).Sum
    [PSCustomObject]@{
      Directory = $_.Name
      SizeMB    = [math]::Round($size / 1MB, 2)
    }
  } |
  Sort-Object SizeMB -Descending |
  Format-Table -AutoSize
