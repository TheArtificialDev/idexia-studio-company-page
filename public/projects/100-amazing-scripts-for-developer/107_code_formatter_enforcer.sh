#!/bin/bash
echo "=== Format Check ==="
FAILURES=0

# JavaScript/TypeScript
JS_FILES=$(npx prettier --list-different "src/**/*.{js,ts,jsx,tsx}" 2>/dev/null)
[ -n "$JS_FILES" ] && { echo "JS/TS unformatted:"; echo "$JS_FILES"; FAILURES=1; }

# Python
PY_FILES=$(python3 -m black --check src/ 2>&1 | grep "would reformat")
[ -n "$PY_FILES" ] && { echo "Python unformatted:"; echo "$PY_FILES"; FAILURES=1; }

[ $FAILURES -eq 0 ] && echo "All files formatted ✓" || exit 1
