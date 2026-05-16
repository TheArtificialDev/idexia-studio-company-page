#!/bin/bash
# Usage: bisect.sh <bad-commit> <good-commit> <test-cmd>
BAD=$1
GOOD=$2
TEST_CMD=$3

git bisect start
git bisect bad $BAD
git bisect good $GOOD
git bisect run bash -c "$TEST_CMD"
git bisect reset
echo "Bisect complete."
