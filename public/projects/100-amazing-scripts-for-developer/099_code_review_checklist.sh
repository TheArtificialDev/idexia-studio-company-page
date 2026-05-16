#!/bin/bash
echo "=== Pre-PR Checklist ==="
PASS=0; FAIL=0

check() {
  eval "$2" && { echo "  ✓ $1"; PASS=$((PASS+1)); } \
            || { echo "  ✗ $1"; FAIL=$((FAIL+1)); }
}

check "No console.log"     "! grep -rq 'console\.log' src/"
check "No TODO in new code" "! git diff main --name-only | xargs grep -l TODO 2>/dev/null | grep -q ."
check "Tests pass"         "npm test --silent 2>/dev/null"
check "No secrets"         "! grep -rqE '(password|secret)\s*=' src/"
check "Linting passes"     "npm run lint --silent 2>/dev/null"

echo ""
echo "Result: $PASS passed, $FAIL failed"
[ $FAIL -gt 0 ] && exit 1 || exit 0
