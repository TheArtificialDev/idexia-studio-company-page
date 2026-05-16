[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [string]$Context,
    [string]$BaselineManifestPath,
    [hashtable]$Labels,
    [hashtable]$Annotations,
    [switch]$SkipIfExists,
    [switch]$WhatIf
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (Test-NamespaceExists -Namespace $Namespace) {
        if ($SkipIfExists) {
            Write-Log -Level WARN -Message "Namespace '$Namespace' already exists. Skipping creation because -SkipIfExists was provided."
        }
        else {
            throw "Namespace '$Namespace' already exists. Use -SkipIfExists to continue without failure."
        }
    }
    else {
        if (-not $WhatIf) {
            Invoke-Kubectl -Arguments @('create', 'namespace', $Namespace) -FailureMessage "Failed to create namespace '$Namespace'"
        }

        Write-Log -Level SUCCESS -Message "Namespace '$Namespace' created."
    }

    if ($Labels -and $Labels.Count -gt 0) {
        $pairs = @()
        foreach ($k in $Labels.Keys) {
            $pairs += "$k=$($Labels[$k])"
        }

        if (-not $WhatIf) {
            Invoke-Kubectl -Arguments @('label', 'namespace', $Namespace) + $pairs + @('--overwrite') -FailureMessage "Failed to label namespace '$Namespace'"
        }

        Write-Log -Message "Applied labels to namespace '$Namespace'."
    }

    if ($Annotations -and $Annotations.Count -gt 0) {
        $pairs = @()
        foreach ($k in $Annotations.Keys) {
            $pairs += "$k=$($Annotations[$k])"
        }

        if (-not $WhatIf) {
            Invoke-Kubectl -Arguments @('annotate', 'namespace', $Namespace) + $pairs + @('--overwrite') -FailureMessage "Failed to annotate namespace '$Namespace'"
        }

        Write-Log -Message "Applied annotations to namespace '$Namespace'."
    }

    if ($BaselineManifestPath) {
        if (-not (Test-Path -Path $BaselineManifestPath)) {
            throw "Baseline manifest path '$BaselineManifestPath' does not exist."
        }

        if (-not $WhatIf) {
            Retry-Command -Action 'apply baseline manifests' -ScriptBlock {
                Invoke-Kubectl -Arguments @('-n', $Namespace, 'apply', '-f', $BaselineManifestPath) -FailureMessage "Failed to apply baseline manifests from '$BaselineManifestPath'"
            } | Out-Null
        }

        Write-Log -Level SUCCESS -Message "Baseline manifests applied from '$BaselineManifestPath'."
    }

    Write-Log -Level SUCCESS -Message "Environment bootstrap completed for namespace '$Namespace'."
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
