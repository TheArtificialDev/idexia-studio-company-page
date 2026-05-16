#!/bin/bash
# Delete merged local branches
git branch --merged main \
  | grep -v '\* main' \
  | grep -v 'main' \
  | xargs -n 1 git branch -d
echo "Cleaned up merged branches."
