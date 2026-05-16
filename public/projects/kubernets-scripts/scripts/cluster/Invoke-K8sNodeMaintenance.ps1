[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$NodeName,
    [ValidateSet('cordon', 'drain', 'uncordon')]
    [string]$Action,
    [string]$Context,
    [int]$GracePeriodSeconds = 60,
    [switch]$DeleteEmptyDirData,
    [switch]$IgnoreDaemonSets = $true,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    Invoke-Kubectl -Arguments @('get', 'node', $NodeName) -FailureMessage "Node '$NodeName' was not found"

    switch ($Action) {
        'cordon' {
            Invoke-Kubectl -Arguments @('cordon', $NodeName) -FailureMessage "Failed to cordon node '$NodeName'"
            Write-Log -Level SUCCESS -Message "Node '$NodeName' cordoned."
        }
        'uncordon' {
            Invoke-Kubectl -Arguments @('uncordon', $NodeName) -FailureMessage "Failed to uncordon node '$NodeName'"
            Write-Log -Level SUCCESS -Message "Node '$NodeName' uncordoned."
        }
        'drain' {
            Confirm-HighImpactAction -Prompt "Draining node '$NodeName' will evict workloads." -Force:$Force

            $drainArgs = @('drain', $NodeName, "--grace-period=$GracePeriodSeconds")
            if ($IgnoreDaemonSets) {
                $drainArgs += '--ignore-daemonsets'
            }
            if ($DeleteEmptyDirData) {
                $drainArgs += '--delete-emptydir-data'
            }
            if ($Force) {
                $drainArgs += '--force'
            }

            Retry-Command -Action "drain node $NodeName" -ScriptBlock {
                Invoke-Kubectl -Arguments $drainArgs -FailureMessage "Failed to drain node '$NodeName'"
            } | Out-Null

            Write-Log -Level SUCCESS -Message "Node '$NodeName' drained."
        }
    }
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
