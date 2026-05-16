const fs = require('fs');
const pkg = JSON.parse(fs.readFileSync('package.json', 'utf8'));

const badge = (label, msg, color) =>
  `![](https://img.shields.io/badge/${encodeURIComponent(label)}-${encodeURIComponent(msg)}-${color})`;

const badges = [
  badge('version', pkg.version, 'blue'),
  badge('license', pkg.license || 'MIT', 'green'),
  badge('node', pkg.engines?.node || '>=18', 'brightgreen'),
  badge('PRs', 'welcome', 'ff69b4'),
].join(' ');

console.log(badges);
// Paste these into your README.md
