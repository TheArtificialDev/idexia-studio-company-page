import requests, os, sys

TOKEN = os.environ.get('GITHUB_TOKEN')
REPO  = sys.argv[1]  # e.g. "owner/repo"

r = requests.get(
    f"https://api.github.com/repos/{REPO}/actions/runs",
    headers={"Authorization": f"token {TOKEN}"},
    params={"per_page": 5}
)
runs = r.json().get('workflow_runs', [])

print(f"Latest runs for {REPO}:")
for run in runs:
    icon = {"success":"✓","failure":"✗","in_progress":"⏳"}.get(run['conclusion'] or run['status'],'?')
    print(f"  {icon} [{run['head_branch']:20}] {run['name'][:40]} — {run['updated_at'][:10]}")
