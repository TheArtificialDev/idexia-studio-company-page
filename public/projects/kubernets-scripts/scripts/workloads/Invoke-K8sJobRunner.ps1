[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [Parameter(Mandatory = $true)]
    [string]$JobManifest,
    [string]$Context,
    [int]$CompletionTimeoutSeconds = 900,
    [switch]$WaitForCompletion = $true,
    [switch]$CleanupOnSuccess,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (-not (Test-NamespaceExists -Namespace $Namespace)) {
        throw "Namespace '$Namespace' does not exist."
    }

    if (-not (Test-Path -Path $JobManifest)) {
        throw "Job manifest '$JobManifest' was not found."
    }

    $jobDef = Get-Content -Path $JobManifest -Raw
    if ($jobDef -notmatch 'kind:\s*Job') {
        throw "Manifest '$JobManifest' does not appear to contain a Job resource."
    }

    if ($Force -eq $false) {
        Confirm-HighImpactAction -Prompt "This will run a one-off job in namespace '$Namespace'." -Force:$false
    }

    Invoke-Kubectl -Arguments @('-n', $Namespace, 'apply', '-f', $JobManifest) -FailureMessage 'Failed to apply Job manifest'

    $jobs = Get-KubectlJson -Arguments @('-n', $Namespace, 'get', 'jobs') -FailureMessage 'Failed to list Jobs after apply'
    $latest = $jobs.items | Sort-Object { $_.metadata.creationTimestamp } -Descending | Select-Object -First 1
    if (-not $latest) {
        throw 'Could not detect created Job name after apply.'
    }

    $jobName = $latest.metadata.name
    Write-Log -Message "Job '$jobName' submitted."

    if ($WaitForCompletion) {
        Invoke-Kubectl -Arguments @('-n', $Namespace, 'wait', "job/$jobName", '--for=condition=complete', "--timeout=${CompletionTimeoutSeconds}s") -FailureMessage "Job '$jobName' did not complete in time"
        Write-Log -Level SUCCESS -Message "Job '$jobName' completed."

        if ($CleanupOnSuccess) {
            Invoke-Kubectl -Arguments @('-n', $Namespace, 'delete', 'job', $jobName) -FailureMessage "Failed to delete Job '$jobName'"
            Write-Log -Level SUCCESS -Message "Job '$jobName' cleaned up."
        }
    }
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
