param([string]$Action="list", [string]$Path="")

$envPath = [System.Environment]::GetEnvironmentVariable("PATH","Machine")
$paths = $envPath -split ";"

switch ($Action) {
    "list"   { $paths | Where-Object {$_} | Sort-Object | ForEach-Object {"  $_"} }
    "add"    {
        if ($paths -notcontains $Path) {
            [System.Environment]::SetEnvironmentVariable("PATH", "$envPath;$Path", "Machine")
            Write-Host "Added: $Path"
        } else { Write-Host "Already in PATH" }
    }
    "remove" {
        $new = ($paths | Where-Object {$_ -ne $Path}) -join ";"
        [System.Environment]::SetEnvironmentVariable("PATH", $new, "Machine")
        Write-Host "Removed: $Path"
    }
}
