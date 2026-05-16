const fs   = require('fs');
const path = require('path');

const strings = new Map();
const re      = /['"`]([A-Z][a-zA-Z ]{5,50}[a-z!?.])['`"]/g;

function scan(dir) {
  for (const f of fs.readdirSync(dir, { withFileTypes: true })) {
    const fp = path.join(dir, f.name);
    if (f.isDirectory() && !f.name.startsWith('.') && f.name !== 'node_modules') scan(fp);
    else if (/\.(jsx?|tsx?)$/.test(f.name)) {
      const txt = fs.readFileSync(fp, 'utf8');
      let m;
      while ((m = re.exec(txt)) !== null) {
        const key = m[1].toLowerCase().replace(/ /g, '_').replace(/[^a-z_]/g, '');
        strings.set(key, m[1]);
      }
    }
  }
}

scan('./src');
const out = Object.fromEntries(strings);
fs.writeFileSync('i18n/en.json', JSON.stringify(out, null, 2));
console.log(`Extracted ${strings.size} strings to i18n/en.json`);
