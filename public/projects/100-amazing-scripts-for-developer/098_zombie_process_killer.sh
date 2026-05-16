#!/bin/bash
echo "Scanning for zombie processes..."
ZOMBIES=$(ps aux | awk '$8=="Z" {print $2, $11}')
if [ -z "$ZOMBIES" ]; then
  echo "No zombies found ✓"
  exit 0
fi
echo "Found:"
echo "$ZOMBIES"
echo ""
read -p "Kill parents to reap zombies? (y/N): " confirm
if [[ "$confirm" == "y" ]]; then
  echo "$ZOMBIES" | awk '{print $1}' | while read pid; do
    PPID=$(ps -o ppid= -p $pid 2>/dev/null)
    [ -n "$PPID" ] && kill -HUP $PPID && echo "Sent HUP to parent $PPID"
  done
fi
