#!/bin/bash
NS=${1:-default}
echo "Resource usage in namespace: $NS"
echo "---"
kubectl top pods -n $NS --sort-by=memory \
  | awk 'NR==1 {print; next}
         {printf "%-40s %8s %8s\n", $1, $2, $3}'
