const { execSync } = require('child_process');
const FORBIDDEN = ['GPL', 'AGPL', 'LGPL', 'EUPL'];

const out = execSync('npx license-checker --json').toString();
const pkgs = JSON.parse(out);

let flagged = 0;
for (const [name, info] of Object.entries(pkgs)) {
  const license = info.licenses || 'UNKNOWN';
  const bad = FORBIDDEN.some(l => license.includes(l));
  if (bad) {
    console.log(`⚠️  ${name}: ${license}`);
    flagged++;
  }
}
console.log(`\n${flagged} flagged of ${Object.keys(pkgs).length} packages`);
