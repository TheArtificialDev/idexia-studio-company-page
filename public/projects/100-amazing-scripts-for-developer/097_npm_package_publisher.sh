#!/bin/bash
echo "=== NPM Publish Pipeline ==="
npm test || { echo "Tests failed. Aborting."; exit 1; }
npm run build || { echo "Build failed. Aborting."; exit 1; }
VERSION=$(node -p "require('./package.json').version")
echo "Publishing v$VERSION..."
npm publish --dry-run
read -p "Looks good? Publish for real? (y/N): " confirm
[[ "$confirm" == "y" ]] && npm publish --access public && echo "Published ✓" || echo "Aborted."
