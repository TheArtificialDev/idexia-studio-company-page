$startup = @()
$regPaths = @(
    "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run",
    "HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
)
foreach ($path in $regPaths) {
    Get-ItemProperty $path -ErrorAction SilentlyContinue |
        Get-Member -MemberType NoteProperty |
        Where-Object Name -notin @('PSPath','PSParentPath','PSChildName','PSDrive','PSProvider') |
        ForEach-Object {
            $startup += [PSCustomObject]@{
                Source = "Registry"
                Name   = $_.Name
                Value  = (Get-ItemProperty $path).$($_.Name)
            }
        }
}
$startup | Format-Table -AutoSize
