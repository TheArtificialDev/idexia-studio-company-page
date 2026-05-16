#!/bin/bash
NAMESPACE=${1:-default}
echo "Watching $NAMESPACE for CrashLoopBackOff pods..."
while true; do
  kubectl get pods -n $NAMESPACE --no-headers \
    | grep CrashLoopBackOff \
    | awk '{print $1}' \
    | while read pod; do
        echo "Restarting: $pod"
        kubectl delete pod $pod -n $NAMESPACE
      done
  sleep 30
done
