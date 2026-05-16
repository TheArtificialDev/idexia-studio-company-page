#!/bin/bash
# urls.txt format: <expected_status> <url>
FILE=${1:-urls.txt}
PASS=0; FAIL=0
while IFS=' ' read -r expected url; do
  actual=$(curl -s -o /dev/null -w "%{http_code}" "$url")
  if [ "$actual" == "$expected" ]; then
    echo "  ✓ [$actual] $url"
    PASS=$((PASS+1))
  else
    echo "  ✗ [expected $expected, got $actual] $url"
    FAIL=$((FAIL+1))
  fi
done < "$FILE"
echo "Result: $PASS passed, $FAIL failed"
