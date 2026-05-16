#!/bin/bash
PATTERN=$1
shift
grep -rn --color=always -C3 "$PATTERN" "$@" \
  | less -R
