[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [string]$Context,
    [string]$OutputDirectory = '.\artifacts',
    [int]$PodLogTailLines = 500,
    [switch]$IncludeEvents = $true
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (-not (Test-NamespaceExists -Namespace $Namespace)) {
        throw "Namespace '$Namespace' does not exist."
    }

    $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
    $root = Join-Path $OutputDirectory "diag-$Namespace-$stamp"
    Ensure-Directory -Path $root

    Invoke-Kubectl -Arguments @('-n', $Namespace, 'get', 'all', '-o', 'wide') -ReturnOutput -FailureMessage 'Failed to collect workload list' |
        Set-Content -Path (Join-Path $root 'workloads.txt')

    Invoke-Kubectl -Arguments @('-n', $Namespace, 'describe', 'all') -ReturnOutput -FailureMessage 'Failed to collect describe output' |
        Set-Content -Path (Join-Path $root 'describe-all.txt')

    if ($IncludeEvents) {
        Invoke-Kubectl -Arguments @('-n', $Namespace, 'get', 'events', '--sort-by=.lastTimestamp') -ReturnOutput -FailureMessage 'Failed to collect events' |
            Set-Content -Path (Join-Path $root 'events.txt')
    }

    $pods = Get-KubectlJson -Arguments @('-n', $Namespace, 'get', 'pods') -FailureMessage 'Failed to list pods for logs'
    $podRoot = Join-Path $root 'pod-logs'
    Ensure-Directory -Path $podRoot

    foreach ($pod in $pods.items) {
        $podName = $pod.metadata.name
        $containerRoot = Join-Path $podRoot $podName
        Ensure-Directory -Path $containerRoot

        foreach ($container in $pod.spec.containers) {
            $containerName = $container.name
            $filePath = Join-Path $containerRoot "$containerName.log"
            try {
                Invoke-Kubectl -Arguments @('-n', $Namespace, 'logs', $podName, '-c', $containerName, '--tail', "$PodLogTailLines") -ReturnOutput -FailureMessage "Failed to collect logs for $podName/$containerName" |
                    Set-Content -Path $filePath
            }
            catch {
                $_.Exception.Message | Set-Content -Path (Join-Path $containerRoot "$containerName.error.txt")
            }
        }
    }

    $zipPath = "$root.zip"
    if (Test-Path -Path $zipPath) {
        Remove-Item -Path $zipPath -Force
    }

    Compress-Archive -Path (Join-Path $root '*') -DestinationPath $zipPath -Force
    Write-Log -Level SUCCESS -Message "Diagnostics bundle created at '$zipPath'."
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
