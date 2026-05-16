const pkg = JSON.parse(require('fs').readFileSync('package.json', 'utf8'));
const scripts = pkg.scripts || {};
const required = ['start', 'build', 'test', 'lint'];
const recommended = ['dev', 'format', 'type-check', 'clean'];

console.log('=== Script Audit ===');
required.forEach(s => {
  const ok = s in scripts;
  console.log(`${ok ? '✓' : '✗ MISSING'} ${s}${ok ? ': ' + scripts[s] : ''}`);
});
console.log('\n--- Recommended ---');
recommended.forEach(s => {
  const ok = s in scripts;
  if (!ok) console.log(`  ⚠ Missing: ${s}`);
});
