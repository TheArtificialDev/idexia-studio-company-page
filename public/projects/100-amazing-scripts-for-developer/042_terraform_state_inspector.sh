#!/bin/bash
# Requires: jq
STATE=${1:-terraform.tfstate}
echo "=== Terraform Resources ==="
jq -r '.resources[] | "\(.type)\t\(.name)"' "$STATE" \
  | sort \
  | awk -F'\t' '{printf "%-40s %s\n", $1, $2}'
echo ""
echo "Total: $(jq '.resources | length' $STATE) resources"
