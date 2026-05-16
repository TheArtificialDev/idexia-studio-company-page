const { execSync } = require('child_process');
const fs = require('fs');

const lastTag = execSync('git describe --tags --abbrev=0').toString().trim();
const log = execSync(`git log ${lastTag}..HEAD --pretty="%s"`).toString();

const categories = { feat: [], fix: [], chore: [], docs: [] };
log.split('\n').filter(Boolean).forEach(line => {
  const m = line.match(/^(\w+)(?:\(.+\))?: (.+)/);
  if (m && categories[m[1]]) categories[m[1]].push(m[2]);
});

let md = `## [Unreleased]\n\n`;
for (const [type, items] of Object.entries(categories)) {
  if (items.length) md += `### ${type}\n${items.map(i=>'- '+i).join('\n')}\n\n`;
}
fs.writeFileSync('CHANGELOG_new.md', md);
console.log('CHANGELOG_new.md written.');
