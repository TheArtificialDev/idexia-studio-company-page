[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [Parameter(Mandatory = $true)]
    [string]$ManifestPath,
    [string]$Context,
    [string[]]$VerifyDeployments,
    [int]$RolloutTimeoutSeconds = 600,
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (-not (Test-Path -Path $ManifestPath)) {
        throw "Manifest path '$ManifestPath' does not exist."
    }

    if (-not (Test-NamespaceExists -Namespace $Namespace)) {
        throw "Namespace '$Namespace' does not exist. Create it before deploying."
    }

    if ($DryRun) {
        Invoke-Kubectl -Arguments @('-n', $Namespace, 'apply', '-f', $ManifestPath, '--dry-run=server') -FailureMessage 'Dry-run apply failed'
        Write-Log -Level SUCCESS -Message 'Dry-run completed successfully.'
        exit 0
    }

    Retry-Command -Action 'apply release manifests' -ScriptBlock {
        Invoke-Kubectl -Arguments @('-n', $Namespace, 'apply', '-f', $ManifestPath) -FailureMessage 'Release apply failed'
    } | Out-Null

    if ($VerifyDeployments -and $VerifyDeployments.Count -gt 0) {
        foreach ($name in $VerifyDeployments) {
            Wait-K8sRollout -Namespace $Namespace -Workload $name -Kind deployment -TimeoutSeconds $RolloutTimeoutSeconds
        }
    }
    else {
        $deployments = Get-KubectlJson -Arguments @('-n', $Namespace, 'get', 'deployments') -FailureMessage 'Failed to query deployments in namespace'
        foreach ($item in $deployments.items) {
            Wait-K8sRollout -Namespace $Namespace -Workload $item.metadata.name -Kind deployment -TimeoutSeconds $RolloutTimeoutSeconds
        }
    }

    Write-Log -Level SUCCESS -Message "Release completed for namespace '$Namespace'."
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
