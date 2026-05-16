# High-Cost Kubernetes Workflows and Script Mapping

This document lists the most complex and error-prone Kubernetes workflows and maps each workflow to the script that automates it.

## 1) Environment Bootstrap and Standardization

Why it is painful:
- Namespace setup is repeated for each team and environment
- Manual labels/annotations and baseline resources are often inconsistent
- Missing one baseline policy can cause security or operational drift

Script:
- `scripts/cluster/New-K8sEnvironment.ps1`

What it handles:
- Namespace creation with existence checks
- Label and annotation standardization
- Baseline manifest apply with retries

## 2) Safe Decommissioning of Environments

Why it is painful:
- Namespace deletion is destructive and often triggered accidentally
- Stuck namespace finalizers are easy to miss
- Teams need confidence that teardown completed fully

Script:
- `scripts/cluster/Remove-K8sEnvironment.ps1`

What it handles:
- Explicit high-impact confirmation gate
- Namespace deletion request and wait-loop validation
- Timeout and actionable failure message

## 3) Node Maintenance Operations Under Pressure

Why it is painful:
- Cordon/drain/uncordon requires precise flags
- Wrong drain options can break workloads
- Retry is needed when pod disruption budgets block eviction

Script:
- `scripts/cluster/Invoke-K8sNodeMaintenance.ps1`

What it handles:
- Single entry point for cordon/drain/uncordon
- Controlled use of force/delete-emptydir-data flags
- Retry-wrapped drain operation

## 4) Releasing Changes with Rollout Confidence

Why it is painful:
- Applying manifests without verification leads to delayed failures
- Teams forget to wait for rollout completion
- Manual rollout checks are repetitive and incomplete

Script:
- `scripts/workloads/Invoke-K8sRelease.ps1`

What it handles:
- Apply with retry and dry-run mode
- Automatic rollout status checks
- Optional targeted deployment verification list

## 5) Bulk Day-2 Workload Operations

Why it is painful:
- Restart/scale across many workloads is repetitive
- Selector mistakes can target wrong resources
- Operators need one script for standard actions

Script:
- `scripts/workloads/Invoke-K8sWorkloadOps.ps1`

What it handles:
- Scale/restart/pause/resume actions
- Targeting by explicit names or label selectors
- Rollout verification after mutating operations

## 6) Running One-Off Jobs (Migrations, Fixups)

Why it is painful:
- High risk of running wrong job in wrong namespace
- Manual follow-up to check completion is easy to forget
- Failed jobs are not always visible fast enough

Script:
- `scripts/workloads/Invoke-K8sJobRunner.ps1`

What it handles:
- Namespace/context checks before apply
- Optional wait for completion with timeout
- Optional automatic cleanup after success

## 7) Incident Diagnostics Collection

Why it is painful:
- During incidents, collecting logs/events/describe output manually is slow
- Incomplete evidence delays root-cause analysis
- Teams need a portable bundle for handoff

Script:
- `scripts/ops/Get-K8sDiagnostics.ps1`

What it handles:
- Namespace state snapshots
- Pod logs per container with per-pod folders
- Event capture and zip artifact packaging

## 8) Backup Before Risky Changes

Why it is painful:
- Operators skip backups because export commands are tedious
- Secret/PVC inclusion must be intentional
- Restorable bundles require structure and consistency

Script:
- `scripts/ops/Export-K8sNamespaceBackup.ps1`

What it handles:
- Export of critical namespace objects to YAML
- Optional secrets and PVCs
- Zip packaging for archival and transfer

## 9) Fast Restore of Namespace Resources

Why it is painful:
- Applying many files manually is error prone
- Restore target namespace confusion causes misconfiguration
- Existing namespace conflicts need confirmation

Script:
- `scripts/ops/Import-K8sNamespaceBackup.ps1`

What it handles:
- Restore from folder or zip
- Namespace detection from backup metadata
- Confirmation gate when target namespace already exists
