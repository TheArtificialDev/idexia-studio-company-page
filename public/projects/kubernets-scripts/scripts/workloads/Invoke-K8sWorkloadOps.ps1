[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Namespace,
    [ValidateSet('scale', 'restart', 'pause', 'resume')]
    [string]$Action,
    [ValidateSet('deployment', 'statefulset')]
    [string]$Kind = 'deployment',
    [string[]]$Names,
    [string]$Selector,
    [int]$Replicas,
    [string]$Context,
    [int]$RolloutTimeoutSeconds = 300
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

. "$PSScriptRoot\..\lib\KubeToolkit.Common.ps1"

try {
    Assert-KubeContext -ExpectedContext $Context

    if (-not (Test-NamespaceExists -Namespace $Namespace)) {
        throw "Namespace '$Namespace' does not exist."
    }

    if ($Action -eq 'scale' -and $PSBoundParameters.ContainsKey('Replicas') -eq $false) {
        throw 'Action scale requires -Replicas.'
    }

    if (-not $Names -and -not $Selector) {
        throw 'Provide either -Names or -Selector to target workloads.'
    }

    $targets = @()
    if ($Names -and $Names.Count -gt 0) {
        $targets = $Names
    }
    else {
        $result = Get-KubectlJson -Arguments @('-n', $Namespace, 'get', $Kind, '-l', $Selector) -FailureMessage "Failed to list $Kind resources with selector '$Selector'"
        $targets = @($result.items | ForEach-Object { $_.metadata.name })
    }

    if (-not $targets -or $targets.Count -eq 0) {
        throw 'No workloads matched the provided filters.'
    }

    foreach ($name in $targets) {
        switch ($Action) {
            'scale' {
                Invoke-Kubectl -Arguments @('-n', $Namespace, 'scale', "$Kind/$name", "--replicas=$Replicas") -FailureMessage "Failed to scale $Kind/$name"
                Wait-K8sRollout -Namespace $Namespace -Workload $name -Kind $Kind -TimeoutSeconds $RolloutTimeoutSeconds
            }
            'restart' {
                Invoke-Kubectl -Arguments @('-n', $Namespace, 'rollout', 'restart', "$Kind/$name") -FailureMessage "Failed to restart $Kind/$name"
                Wait-K8sRollout -Namespace $Namespace -Workload $name -Kind $Kind -TimeoutSeconds $RolloutTimeoutSeconds
            }
            'pause' {
                if ($Kind -ne 'deployment') {
                    throw 'Pause is only supported for deployments.'
                }

                Invoke-Kubectl -Arguments @('-n', $Namespace, 'rollout', 'pause', "deployment/$name") -FailureMessage "Failed to pause deployment/$name"
            }
            'resume' {
                if ($Kind -ne 'deployment') {
                    throw 'Resume is only supported for deployments.'
                }

                Invoke-Kubectl -Arguments @('-n', $Namespace, 'rollout', 'resume', "deployment/$name") -FailureMessage "Failed to resume deployment/$name"
                Wait-K8sRollout -Namespace $Namespace -Workload $name -Kind deployment -TimeoutSeconds $RolloutTimeoutSeconds
            }
        }

        Write-Log -Level SUCCESS -Message "Completed '$Action' on $Kind/$name."
    }
}
catch {
    Write-Log -Level ERROR -Message $_.Exception.Message
    exit 1
}
