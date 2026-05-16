#!/bin/bash
echo "=== Git Whoops Undoer ==="
echo "1. Undo last commit (keep changes staged)"
echo "2. Undo last commit (discard changes)"
echo "3. Unstage all files"
echo "4. Discard all working directory changes"
read -p "Choice: " choice
case $choice in
  1) git reset --soft HEAD~1 && echo "Done: commit undone, changes staged" ;;
  2) git reset --hard HEAD~1 && echo "Done: commit + changes gone" ;;
  3) git restore --staged . && echo "Done: all files unstaged" ;;
  4) git checkout -- . && echo "Done: working dir restored" ;;
  *) echo "Cancelled" ;;
esac
