[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$BackupPath,
    [string]$Context,
    [switch]$SkipNamespaceYaml,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (-not (Test-Path -Path $BackupPath)) {
        throw "Backup path '$BackupPath' does not exist."
    }

    $workDir = Join-Path $env:TEMP ("k8s-restore-" + [Guid]::NewGuid().ToString('N'))
    Ensure-Directory -Path $workDir

    if ((Get-Item -Path $BackupPath).PSIsContainer) {
        Copy-Item -Path (Join-Path $BackupPath '*') -Destination $workDir -Recurse -Force
    }
    else {
        Expand-Archive -Path $BackupPath -DestinationPath $workDir -Force
    }

    $namespaceYaml = Get-ChildItem -Path $workDir -Recurse -Filter 'namespace.yaml' | Select-Object -First 1
    if (-not $namespaceYaml) {
        throw "No namespace.yaml found in '$BackupPath'."
    }

    $namespaceYamlRaw = Get-Content -Path $namespaceYaml.FullName -Raw
    $namespaceMatch = [regex]::Match($namespaceYamlRaw, '(?m)^\s*name\s*:\s*([\w\-\.]+)\s*$')
    $namespaceName = $namespaceMatch.Groups[1].Value
    if (-not $namespaceName) {
        throw 'Could not determine namespace name from namespace.yaml.'
    }

    if (Test-NamespaceExists -Namespace $namespaceName) {
        Confirm-HighImpactAction -Prompt "Namespace '$namespaceName' already exists. Restore may overwrite resources." -Force:$Force
    }

    if (-not $SkipNamespaceYaml) {
        Invoke-Kubectl -Arguments @('apply', '-f', $namespaceYaml.FullName) -FailureMessage 'Failed to restore namespace.yaml'
    }

    $resourceFiles = Get-ChildItem -Path $workDir -Recurse -Filter '*.yaml' |
        Where-Object { $_.Name -ne 'namespace.yaml' }

    foreach ($file in $resourceFiles) {
        try {
            Invoke-Kubectl -Arguments @('-n', $namespaceName, 'apply', '-f', $file.FullName) -FailureMessage "Failed applying $($file.Name)"
        }
        catch {
            Write-Log -Level WARN -Message "Failed to apply $($file.Name): $($_.Exception.Message)"
        }
    }

    Write-Log -Level SUCCESS -Message "Restore completed for namespace '$namespaceName'."
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
finally {
    if ($workDir -and (Test-Path -Path $workDir)) {
        Remove-Item -Path $workDir -Recurse -Force -ErrorAction SilentlyContinue
    }
}
