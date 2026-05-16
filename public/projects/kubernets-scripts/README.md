# Kubernetes Operations Toolkit (Windows PowerShell)

This repository provides production-focused Windows PowerShell scripts that automate common Kubernetes workflows from environment setup to operations and decommissioning.

## Why These Workflows

The scripts target workflows that are often:
- Time consuming
- Complex and multi-step
- Error prone during pressure situations

See `docs/WORKFLOWS.md` for the complete breakdown.

## Prerequisites

- Windows PowerShell 5.1+ or PowerShell 7+
- `kubectl` installed and available in PATH
- Access to at least one Kubernetes cluster/context
- Permissions for the operations you execute

## Folder Structure

- `scripts/lib/KubeToolkit.Common.ps1`: shared retry, validation, and logging utilities
- `scripts/cluster`: cluster and namespace lifecycle scripts
- `scripts/workloads`: release and workload operations scripts
- `scripts/ops`: diagnostics and recovery scripts
- `docs`: workflow details and usage examples

## Scripts Included

### Cluster lifecycle

1. `scripts/cluster/New-K8sEnvironment.ps1`
- Creates namespace
- Applies labels/annotations
- Applies baseline manifests

2. `scripts/cluster/Remove-K8sEnvironment.ps1`
- Safely decommissions namespace
- Waits for full deletion
- Confirmation gate for destructive action

3. `scripts/cluster/Invoke-K8sNodeMaintenance.ps1`
- Cordon, drain, uncordon operations
- Retry support for drain
- Optional force gating

### Workload operations

4. `scripts/workloads/Invoke-K8sRelease.ps1`
- Applies release manifests
- Optional server-side dry run
- Rollout verification for deployments

5. `scripts/workloads/Invoke-K8sWorkloadOps.ps1`
- Scale/restart/pause/resume workloads
- Supports list-based or label-selector targeting
- Rollout wait after mutating operations

6. `scripts/workloads/Invoke-K8sJobRunner.ps1`
- Runs one-off Job manifests
- Optional wait for completion
- Optional cleanup on success

### Incident/recovery

7. `scripts/ops/Get-K8sDiagnostics.ps1`
- Captures namespace workload state
- Collects describe output, events, and pod logs
- Produces zipped diagnostics bundle

8. `scripts/ops/Export-K8sNamespaceBackup.ps1`
- Exports key namespace resources to YAML
- Optional secret export
- Produces zipped backup bundle

9. `scripts/ops/Import-K8sNamespaceBackup.ps1`
- Restores namespace resource bundle
- Supports zip or folder source
- Confirmation gate when namespace exists

## Quick Start

Open PowerShell at repository root and execute scripts directly.

Example: create a namespace environment

```powershell
.\scripts\cluster\New-K8sEnvironment.ps1 `
  -Namespace team-dev `
  -Context my-cluster-context `
  -BaselineManifestPath .\manifests\baseline
```

Example: deploy and verify rollout

```powershell
.\scripts\workloads\Invoke-K8sRelease.ps1 `
  -Namespace team-dev `
  -ManifestPath .\manifests\release `
  -Context my-cluster-context
```

Example: gather diagnostics

```powershell
.\scripts\ops\Get-K8sDiagnostics.ps1 `
  -Namespace team-dev `
  -Context my-cluster-context `
  -OutputDirectory .\artifacts
```

For complete examples and parameter guidance, see `docs/USAGE_GUIDE.md`.
