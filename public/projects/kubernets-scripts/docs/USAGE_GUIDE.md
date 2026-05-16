# Usage Guide

All examples below assume PowerShell is opened at repository root.

## Shared Safety Pattern

Most scripts include:
- Context validation (`-Context`)
- Namespace existence checks
- Retry or timeout behavior
- Explicit confirmation for destructive actions

## 1. New-K8sEnvironment.ps1

Create namespace and apply baseline config.

```powershell
.\scripts\cluster\New-K8sEnvironment.ps1 `
  -Namespace platform-dev `
  -Context prod-cluster `
  -BaselineManifestPath .\manifests\baseline `
  -Labels @{owner='platform';tier='backend'} `
  -Annotations @{costCenter='cc-104'}
```

Useful flags:
- `-SkipIfExists`: do not fail if namespace already exists
- `-WhatIf`: validate behavior without writing

## 2. Remove-K8sEnvironment.ps1

Safely delete namespace and wait for removal.

```powershell
.\scripts\cluster\Remove-K8sEnvironment.ps1 `
  -Namespace platform-dev `
  -Context prod-cluster `
  -WaitTimeoutSeconds 900
```

Use `-Force` to skip confirmation prompt.

## 3. Invoke-K8sNodeMaintenance.ps1

Drain node with safe options.

```powershell
.\scripts\cluster\Invoke-K8sNodeMaintenance.ps1 `
  -NodeName worker-01 `
  -Action drain `
  -Context prod-cluster `
  -DeleteEmptyDirData
```

Other actions:
- `-Action cordon`
- `-Action uncordon`

## 4. Invoke-K8sRelease.ps1

Apply manifests and verify rollouts.

```powershell
.\scripts\workloads\Invoke-K8sRelease.ps1 `
  -Namespace platform-dev `
  -ManifestPath .\manifests\release `
  -Context prod-cluster `
  -RolloutTimeoutSeconds 600
```

Dry-run only:

```powershell
.\scripts\workloads\Invoke-K8sRelease.ps1 `
  -Namespace platform-dev `
  -ManifestPath .\manifests\release `
  -Context prod-cluster `
  -DryRun
```

## 5. Invoke-K8sWorkloadOps.ps1

Restart selected deployments.

```powershell
.\scripts\workloads\Invoke-K8sWorkloadOps.ps1 `
  -Namespace platform-dev `
  -Action restart `
  -Kind deployment `
  -Names api,worker `
  -Context prod-cluster
```

Scale by selector:

```powershell
.\scripts\workloads\Invoke-K8sWorkloadOps.ps1 `
  -Namespace platform-dev `
  -Action scale `
  -Kind deployment `
  -Selector app=platform `
  -Replicas 6 `
  -Context prod-cluster
```

## 6. Invoke-K8sJobRunner.ps1

Run migration job and wait to finish.

```powershell
.\scripts\workloads\Invoke-K8sJobRunner.ps1 `
  -Namespace platform-dev `
  -JobManifest .\jobs\db-migration.yaml `
  -Context prod-cluster `
  -CompletionTimeoutSeconds 1800 `
  -CleanupOnSuccess
```

## 7. Get-K8sDiagnostics.ps1

Capture evidence bundle for incident response.

```powershell
.\scripts\ops\Get-K8sDiagnostics.ps1 `
  -Namespace platform-dev `
  -Context prod-cluster `
  -OutputDirectory .\artifacts `
  -PodLogTailLines 1000
```

## 8. Export-K8sNamespaceBackup.ps1

Create a portable backup before risky changes.

```powershell
.\scripts\ops\Export-K8sNamespaceBackup.ps1 `
  -Namespace platform-dev `
  -Context prod-cluster `
  -OutputDirectory .\backups `
  -IncludePersistentVolumeClaims `
  -IncludeSecrets
```

## 9. Import-K8sNamespaceBackup.ps1

Restore from backup folder or zip.

```powershell
.\scripts\ops\Import-K8sNamespaceBackup.ps1 `
  -BackupPath .\backups\platform-dev-20260427-200000.zip `
  -Context prod-cluster
```

Use `-Force` to skip overwrite confirmation when namespace already exists.

## Troubleshooting

- Context mismatch error:
  - Verify active context with `kubectl config current-context`
  - Pass matching value through `-Context`
- Resource permission errors:
  - Validate RBAC permissions for current identity
- Rollout timeout:
  - Inspect events and pod logs, then run diagnostics script
