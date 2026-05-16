#!/bin/bash
echo "Running TypeScript check..."
npx tsc --noEmit 2>&1 \
  | grep "error TS" \
  | awk -F'(' '{print $1}' \
  | sort | uniq -c | sort -rn \
  | awk '{printf "%3d errors — %s\n", $1, $2}'
echo ""
TOTAL=$(npx tsc --noEmit 2>&1 | grep -c "error TS" || true)
echo "Total errors: $TOTAL"
