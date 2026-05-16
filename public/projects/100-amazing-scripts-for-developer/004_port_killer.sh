#!/bin/bash
PORT=$1
PID=$(lsof -ti tcp:$PORT)
if [ -z "$PID" ]; then
  echo "Nothing on port $PORT"
else
  kill -9 $PID
  echo "Killed PID $PID on port $PORT"
fi
