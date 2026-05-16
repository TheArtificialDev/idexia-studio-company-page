#!/bin/bash
# Requires: stubgen (part of mypy)
PACKAGE=${1:-.}
OUTPUT=${2:-stubs}
echo "Generating stubs for: $PACKAGE"
stubgen -p "$PACKAGE" -o "$OUTPUT" --quiet
echo "Stubs written to: $OUTPUT"
echo ""
echo "Files generated:"
find "$OUTPUT" -name "*.pyi" | head -20
