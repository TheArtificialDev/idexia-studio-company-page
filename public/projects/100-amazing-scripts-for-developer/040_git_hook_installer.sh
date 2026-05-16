#!/bin/bash
HOOK=".git/hooks/pre-commit"
cat > $HOOK << 'EOF'
#!/bin/bash
echo "Running pre-commit checks..."
npm run lint --silent || { echo "Lint failed!"; exit 1; }
npm test --silent || { echo "Tests failed!"; exit 1; }
echo "All checks passed ✓"
EOF
chmod +x $HOOK
echo "Pre-commit hook installed."
