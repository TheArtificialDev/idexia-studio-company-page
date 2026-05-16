#!/bin/bash
CONTAINERS=("$@")
if [ ${#CONTAINERS[@]} -eq 0 ]; then
  CONTAINERS=($(docker ps --format "{{.Names}}"))
fi
COLORS=("\x1b[32m" "\x1b[33m" "\x1b[34m" "\x1b[35m" "\x1b[36m")
i=0
for name in "${CONTAINERS[@]}"; do
  COLOR="${COLORS[$((i % ${#COLORS[@]}))]}"
  docker logs -f "$name" 2>&1 | sed "s/^/${COLOR}[$name]\x1b[0m /" &
  i=$((i+1))
done
wait
