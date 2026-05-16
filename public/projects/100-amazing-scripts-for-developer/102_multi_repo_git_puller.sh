#!/bin/bash
ROOT=${1:-.}
echo "Pulling all repos in: $ROOT"
for dir in "$ROOT"/*/; do
  if [ -d "$dir/.git" ]; then
    echo -n "  $(basename $dir): "
    git -C "$dir" pull --quiet origin main 2>&1 \
      && echo "up to date" \
      || echo "FAILED"
  fi
done
