Set-StrictMode -Version Latest

function Write-Log {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Message,
        [ValidateSet('INFO', 'WARN', 'ERROR', 'SUCCESS')]
        [string]$Level = 'INFO'
    )

    $timestamp = Get-Date -Format 'yyyy-MM-dd HH:mm:ss'
    switch ($Level) {
        'INFO' { $color = 'Cyan' }
        'WARN' { $color = 'Yellow' }
        'ERROR' { $color = 'Red' }
        'SUCCESS' { $color = 'Green' }
        default { $color = 'White' }
    }

    Write-Host "[$timestamp] [$Level] $Message" -ForegroundColor $color
}

function Assert-Command {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Name
    )

    $cmd = Get-Command -Name $Name -ErrorAction SilentlyContinue
    if (-not $cmd) {
        throw "Required command '$Name' was not found in PATH. Install it and try again."
    }
}

function Invoke-Checked {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [scriptblock]$ScriptBlock,
        [Parameter(Mandatory = $true)]
        [string]$ErrorMessage,
        [switch]$ReturnOutput
    )

    try {
        if ($ReturnOutput) {
            return & $ScriptBlock 2>&1
        }

        & $ScriptBlock 2>&1 | Out-Null
    }
    catch {
        throw "$ErrorMessage. Details: $($_.Exception.Message)"
    }
}

function Retry-Command {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [scriptblock]$ScriptBlock,
        [int]$MaxAttempts = 5,
        [int]$DelaySeconds = 5,
        [string]$Action = 'operation'
    )

    $attempt = 1
    while ($attempt -le $MaxAttempts) {
        try {
            return & $ScriptBlock
        }
        catch {
            if ($attempt -ge $MaxAttempts) {
                throw "Failed $Action after $MaxAttempts attempts. Last error: $($_.Exception.Message)"
            }

            Write-Log -Level WARN -Message "Attempt $attempt/$MaxAttempts for $Action failed: $($_.Exception.Message). Retrying in $DelaySeconds seconds..."
            Start-Sleep -Seconds $DelaySeconds
            $attempt++
        }
    }
}

function Assert-KubeContext {
    [CmdletBinding()]
    param(
        [string]$ExpectedContext
    )

    Assert-Command -Name kubectl

    $current = (kubectl config current-context 2>$null)
    if (-not $current) {
        throw 'No Kubernetes context selected. Run kubectl config use-context <name> first.'
    }

    if ($ExpectedContext -and $current.Trim() -ne $ExpectedContext.Trim()) {
        throw "Active context '$current' does not match expected context '$ExpectedContext'."
    }

    Write-Log -Message "Using Kubernetes context '$current'."
}

function Invoke-Kubectl {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments,
        [switch]$ReturnOutput,
        [string]$FailureMessage = 'kubectl command failed'
    )

    $command = "kubectl $($Arguments -join ' ')"
    Write-Log -Message "Running: $command"

    if ($ReturnOutput) {
        $output = & kubectl @Arguments 2>&1
        if ($LASTEXITCODE -ne 0) {
            throw "$FailureMessage. Command: $command. Output: $output"
        }

        return $output
    }

    & kubectl @Arguments 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "$FailureMessage. Command: $command"
    }
}

function Get-KubectlJson {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments,
        [string]$FailureMessage = 'Failed to parse kubectl JSON output'
    )

    $output = Invoke-Kubectl -Arguments ($Arguments + @('-o', 'json')) -ReturnOutput -FailureMessage $FailureMessage
    try {
        return $output | ConvertFrom-Json -ErrorAction Stop
    }
    catch {
        throw "$FailureMessage. Details: $($_.Exception.Message)"
    }
}

function Ensure-Directory {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Path
    )

    if (-not (Test-Path -Path $Path)) {
        New-Item -Path $Path -ItemType Directory -Force | Out-Null
    }
}

function Wait-K8sRollout {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Namespace,
        [Parameter(Mandatory = $true)]
        [string]$Workload,
        [ValidateSet('deployment', 'statefulset', 'daemonset')]
        [string]$Kind = 'deployment',
        [int]$TimeoutSeconds = 300
    )

    Invoke-Kubectl -Arguments @('-n', $Namespace, 'rollout', 'status', "$Kind/$Workload", "--timeout=${TimeoutSeconds}s") -FailureMessage "Rollout failed for $Kind/$Workload"
}

function Test-NamespaceExists {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Namespace
    )

    & kubectl get ns $Namespace 1>$null 2>$null
    return ($LASTEXITCODE -eq 0)
}

function Confirm-HighImpactAction {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory = $true)]
        [string]$Prompt,
        [switch]$Force
    )

    if ($Force) {
        return
    }

    $answer = Read-Host "$Prompt Type YES to continue"
    if ($answer -ne 'YES') {
        throw 'Operation cancelled by user.'
    }
}
