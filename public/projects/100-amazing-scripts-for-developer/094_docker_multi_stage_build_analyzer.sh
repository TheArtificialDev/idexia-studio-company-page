#!/bin/bash
IMAGE=${1:-myapp}
echo "Building $IMAGE..."
docker build -t $IMAGE . 2>&1 | tail -5
echo ""
echo "=== Layer Analysis ==="
docker history $IMAGE --format "{{.Size}}\t{{.CreatedBy}}" \
  | grep -v "0B" \
  | head -20 \
  | awk -F'\t' '{printf "%-10s %s\n", $1, substr($2,0,80)}'
echo ""
echo "Total: $(docker inspect $IMAGE --format='{{.Size}}' | numfmt --to=iec)"
