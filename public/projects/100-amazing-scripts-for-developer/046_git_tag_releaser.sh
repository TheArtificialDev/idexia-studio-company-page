#!/bin/bash
PART=${1:-patch}  # major|minor|patch
OLD=$(node -p "require('./package.json').version")
npm version $PART -m "chore: release v%s" --no-git-tag-version
NEW=$(node -p "require('./package.json').version")
git add package.json package-lock.json
git commit -m "chore: release v$NEW"
git tag -a "v$NEW" -m "Release v$NEW"
git push origin main --tags
echo "Released: $OLD → $NEW"
