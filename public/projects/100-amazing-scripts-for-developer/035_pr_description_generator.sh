#!/bin/bash
BASE=${1:-main}
BRANCH=$(git branch --show-current)
echo "## Changes in `$BRANCH`"
echo ""
echo "### Commits"
git log $BASE..$BRANCH --pretty="- %s" | head -20
echo ""
echo "### Files Changed"
git diff --name-only $BASE..$BRANCH | head -20
echo ""
echo "_Auto-generated. Please edit before submitting._"
