#!/bin/bash
REF=${1:-HEAD}
NAME=${2:-$(basename $(git rev-parse --show-toplevel))}
STAMP=$(date +%Y%m%d)
OUTPUT="${NAME}_${REF//\//_}_${STAMP}.zip"

git archive --format=zip --prefix="${NAME}/" $REF -o "$OUTPUT"
echo "Archived $REF to: $OUTPUT"
unzip -l "$OUTPUT" | tail -5
