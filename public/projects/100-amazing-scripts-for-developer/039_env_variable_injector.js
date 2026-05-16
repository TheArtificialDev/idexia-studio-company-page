const fs = require('fs');
require('dotenv').config();

const template = fs.readFileSync('config.template.json', 'utf8');
const output = template.replace(/{{(\w+)}}/g, (_, key) => {
  const val = process.env[key];
  if (!val) {
    console.warn(`WARNING: ${key} not found in .env`);
    return `{{MISSING:${key}}}`;
  }
  return val;
});
fs.writeFileSync('config.json', output);
console.log('config.json generated');
