const fs = require('fs');
const cov = JSON.parse(fs.readFileSync('coverage/coverage-summary.json','utf8'));
const pct = cov.total.lines.pct;
const color = pct >= 80 ? '#4caf50' : pct >= 60 ? '#ff9800' : '#f44336';

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="120" height="20">
  <rect width="60" height="20" fill="#555"/>
  <rect x="60" width="60" height="20" fill="${color}"/>
  <text x="30" y="14" fill="#fff" font-size="11" text-anchor="middle" font-family="Arial">coverage</text>
  <text x="90" y="14" fill="#fff" font-size="11" text-anchor="middle" font-family="Arial">${pct}%</text>
</svg>`;

fs.writeFileSync('coverage-badge.svg', svg);
console.log(`Badge: ${pct}%`);
