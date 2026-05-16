import subprocess, sys

def audit():
    result = subprocess.run(
        ['pip', 'list', '--outdated', '--format=columns'],
        capture_output=True, text=True
    )
    lines = result.stdout.strip().split('\n')[2:]
    if not lines or lines == ['']:
        print("All packages up-to-date ✓")
        return
    print(f"{'Package':<25} {'Current':<12} {'Latest'}")
    print("-" * 50)
    for line in lines:
        parts = line.split()
        print(f"{parts[0]:<25} {parts[1]:<12} {parts[2]}")

audit()
