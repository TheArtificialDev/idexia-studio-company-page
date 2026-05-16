#!/bin/bash
echo "Docker Image Size Report"
echo "========================"
docker images --format "{{.Repository}}:{{.Tag}}\t{{.Size}}" \
  | sort -t$'\t' -k2 -h -r \
  | awk -F'\t' '{printf "%-50s %s\n", $1, $2}'
