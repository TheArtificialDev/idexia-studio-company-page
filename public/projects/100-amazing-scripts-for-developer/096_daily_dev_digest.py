import subprocess, datetime

today = datetime.date.today().isoformat()
print(f"=== Dev Digest: {today} ===")

# Today's commits
commits = subprocess.run(
    ['git','log','--oneline','--after',today,'--author','HEAD'],
    capture_output=True, text=True
).stdout.strip()
print(f"\nCommits today:\n" + (commits or "  (none)"))

# TODOs
todos = subprocess.run(
    ['grep','-rn','TODO','src/','--include=*.py','--include=*.ts'],
    capture_output=True, text=True
).stdout.strip().split('\n')
print(f"\nOpen TODOs: {len([t for t in todos if t])}")
for t in todos[:5]:
    print(f"  {t}")
