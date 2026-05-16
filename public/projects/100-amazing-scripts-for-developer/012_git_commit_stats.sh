#!/bin/bash
echo "=== Commit Stats by Author ==="
git log --format='%aN' \
  | sort | uniq -c \
  | sort -rn \
  | awk '{printf "%4d commits — %s\n", $1, $2}'
