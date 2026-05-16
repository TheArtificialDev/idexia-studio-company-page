[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [string]$Context,
    [int]$WaitTimeoutSeconds = 600,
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

    Confirm-HighImpactAction -Prompt "This will delete namespace '$Namespace' and all contained resources." -Force:$Force

    Invoke-Kubectl -Arguments @('delete', 'namespace', $Namespace, '--wait=false') -FailureMessage "Failed to request deletion for namespace '$Namespace'"

    Write-Log -Message "Waiting for namespace '$Namespace' to terminate (timeout: $WaitTimeoutSeconds seconds)."

    $start = Get-Date
    while ((Get-Date) -lt $start.AddSeconds($WaitTimeoutSeconds)) {
        if (-not (Test-NamespaceExists -Namespace $Namespace)) {
            Write-Log -Level SUCCESS -Message "Namespace '$Namespace' has been removed."
            exit 0
        }

        Start-Sleep -Seconds 5
    }

    throw "Timed out waiting for namespace '$Namespace' deletion. Check finalizers with: kubectl get ns $Namespace -o json"
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
