#!/bin/bash
# Usage: branch-namer "PROJ-123 Fix the login bug on mobile"
INPUT="$1"
TICKET=$(echo "$INPUT" | grep -oP '^[A-Z]+-[0-9]+')
SLUG=$(echo "$INPUT" \
  | sed 's/^[A-Z]*-[0-9]* //' \
  | tr '[:upper:]' '[:lower:]' \
  | tr -cs 'a-z0-9' '-' \
  | sed 's/-$//')
BRANCH="$TICKET/$SLUG"
echo "$BRANCH"
git checkout -b "$BRANCH"
