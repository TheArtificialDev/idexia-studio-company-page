#!/bin/bash
echo "=== Git Stash Manager ==="
git stash list
echo ""
echo "Actions: [a]pply  [d]rop  [s]how  [q]uit"
read -p "Choice + index (e.g. a 0): " action index
case $action in
  a) git stash apply stash@{$index} ;;
  d) git stash drop stash@{$index} ;;
  s) git stash show -p stash@{$index} ;;
  q) exit 0 ;;
esac
