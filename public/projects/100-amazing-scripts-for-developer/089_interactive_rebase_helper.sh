#!/bin/bash
N=${1:-10}
echo "Last $N commits (for interactive rebase):"
git log --oneline -$N | nl -ba
echo ""
read -p "Rebase last N commits [enter N]: " count
git rebase -i HEAD~${count:-5}
