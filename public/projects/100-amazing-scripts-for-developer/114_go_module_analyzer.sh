#!/bin/bash
echo "=== Go Module Analysis ==="
echo ""
echo "Direct dependencies:"
go list -m -json all 2>/dev/null | python3 -c "
import sys, json
data = sys.stdin.read()
mods = [json.loads(m) for m in data.replace('}\n{', '}|||{').split('|||')]
for m in mods:
    if not m.get('Indirect', False):
        print(f'  {m[\"Path\"]:50} {m.get(\"Version\",\"\")}')
"
echo ""
echo "Checking for vulnerabilities..."
govulncheck ./... 2>/dev/null || echo "(govulncheck not installed — run: go install golang.org/x/vuln/cmd/govulncheck@latest)"
