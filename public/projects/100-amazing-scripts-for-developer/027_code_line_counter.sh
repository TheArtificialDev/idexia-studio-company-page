#!/bin/bash
# Requires: cloc (brew install cloc / apt install cloc)
cloc . \
  --exclude-dir=node_modules,vendor,.git,dist,build \
  --exclude-ext=json,lock,yaml,yml \
  --quiet
