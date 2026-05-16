const fs   = require('fs');
const path = require('path');

const cssFile   = process.argv[2] || 'dist/styles.css';
const srcGlob   = process.argv[3] || 'src';

const css = fs.readFileSync(cssFile, 'utf8');
const allClasses = [...css.matchAll(/\.([a-z][a-z0-9_:-]+)\s*\{/g)].map(m=>m[1]);

function findUsed(dir) {
  let found = new Set();
  for (const f of fs.readdirSync(dir, { withFileTypes: true })) {
    const fp = path.join(dir, f.name);
    if (f.isDirectory()) findUsed(fp).forEach(c => found.add(c));
    else if (/\.(jsx|tsx|html|vue)$/.test(f.name)) {
      const txt = fs.readFileSync(fp, 'utf8');
      allClasses.filter(c => txt.includes(c)).forEach(c => found.add(c));
    }
  }
  return found;
}

const used   = findUsed(srcGlob);
const unused = allClasses.filter(c => !used.has(c));
console.log(`Total: ${allClasses.length} | Used: ${used.size} | Unused: ${unused.length}`);
