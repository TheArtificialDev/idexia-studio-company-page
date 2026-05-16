#!/bin/bash
# Install as: .git/hooks/commit-msg
MSG=$(cat "$1")
PATTERN="^(feat|fix|chore|docs|style|refactor|perf|test|ci|build)(\(.+\))?: .{10,}"

if ! echo "$MSG" | grep -qP "$PATTERN"; then
  echo ""
  echo "❌ Invalid commit message format."
  echo "   Expected: type(scope): description (min 10 chars)"
  echo "   Example:  feat(auth): add OAuth2 login support"
  echo "   Types: feat fix chore docs style refactor perf test ci build"
  echo ""
  exit 1
fi
