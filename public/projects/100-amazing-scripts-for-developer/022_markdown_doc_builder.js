const fs   = require('fs');
const path = require('path');

function extractDocs(file) {
  const src = fs.readFileSync(file, 'utf8');
  const re  = /\/\*\*([\s\S]*?)\*\//g;
  const docs = [];
  let m;
  while ((m = re.exec(src)) !== null) {
    docs.push(m[1].replace(/^\s*\* ?/gm, '').trim());
  }
  return docs;
}

const files = fs.readdirSync('./src').filter(f => f.endsWith('.js'));
let md = '# API Reference\n\n';
files.forEach(f => {
  const docs = extractDocs(`./src/${f}`);
  if (docs.length) {
    md += `## ${f}\n\n` + docs.map(d=>`> ${d}`).join('\n\n') + '\n\n';
  }
});
fs.writeFileSync('API.md', md);
console.log('API.md generated.');
