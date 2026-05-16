#!/bin/bash
grep -rn --include="*.py" --include="*.js" --include="*.ts" \
  -E "(TODO|FIXME|HACK|XXX)" "${1:-.}" \
  | awk -F: '{printf "%-50s line %-5s %s\n", $1, $2, $3}' \
  | sort
