const { execSync, spawnSync } = require('child_process');
const readline = require('readline');
const pkg = JSON.parse(require('fs').readFileSync('package.json', 'utf8'));
const scripts = Object.keys(pkg.scripts || {});

console.log('Select a script to run:');
scripts.forEach((s, i) => console.log(`  [${i+1}] ${s}`));

const rl = readline.createInterface({ input: process.stdin });
rl.question('> ', ans => {
  rl.close();
  const idx = parseInt(ans) - 1;
  if (scripts[idx]) {
    console.log(`Running: npm run ${scripts[idx]}\n`);
    spawnSync('npm', ['run', scripts[idx]], { stdio: 'inherit' });
  } else {
    console.log('Invalid selection');
  }
});
