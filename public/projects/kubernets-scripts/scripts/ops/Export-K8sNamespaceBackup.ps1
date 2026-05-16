[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [string]$Context,
    [string]$OutputDirectory = '.\backups',
    [switch]$IncludeSecrets,
    [switch]$IncludePersistentVolumeClaims = $true
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (-not (Test-NamespaceExists -Namespace $Namespace)) {
        throw "Namespace '$Namespace' does not exist."
    }

    Ensure-Directory -Path $OutputDirectory
    $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    $target = Join-Path $OutputDirectory "$Namespace-$stamp"
    Ensure-Directory -Path $target

    $kinds = @('configmap', 'service', 'deployment', 'statefulset', 'daemonset', 'ingress', 'serviceaccount', 'role', 'rolebinding', 'networkpolicy', 'horizontalpodautoscaler')
    if ($IncludePersistentVolumeClaims) {
        $kinds += 'persistentvolumeclaim'
    }
    if ($IncludeSecrets) {
        $kinds += 'secret'
    }

    foreach ($kind in $kinds) {
        try {
            Invoke-Kubectl -Arguments @('-n', $Namespace, 'get', $kind, '-o', 'yaml') -ReturnOutput -FailureMessage "Failed exporting $kind" |
                Set-Content -Path (Join-Path $target "$kind.yaml")
        }
        catch {
            Write-Log -Level WARN -Message "Skipping $kind export. Details: $($_.Exception.Message)"
        }
    }

    Invoke-Kubectl -Arguments @('get', 'namespace', $Namespace, '-o', 'yaml') -ReturnOutput -FailureMessage 'Failed exporting namespace definition' |
        Set-Content -Path (Join-Path $target 'namespace.yaml')

    $zipPath = "$target.zip"
    if (Test-Path -Path $zipPath) {
        Remove-Item -Path $zipPath -Force
    }

    Compress-Archive -Path (Join-Path $target '*') -DestinationPath $zipPath -Force
    Write-Log -Level SUCCESS -Message "Backup created at '$zipPath'."
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
