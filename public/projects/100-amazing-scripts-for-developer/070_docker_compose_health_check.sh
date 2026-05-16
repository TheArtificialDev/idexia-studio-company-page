#!/bin/bash
TIMEOUT=120
ELAPSED=0
echo "Waiting for services to be healthy..."
while true; do
  UNHEALTHY=$(docker-compose ps | grep -c "unhealthy\|starting")
  [ "$UNHEALTHY" -eq 0 ] && break
  [ "$ELAPSED" -ge "$TIMEOUT" ] && { echo "Timeout!"; exit 1; }
  sleep 3; ELAPSED=$((ELAPSED + 3))
  echo "  Waiting... ($ELAPSED s) — $UNHEALTHY service(s) not ready"
done
echo "All services healthy ✓"
