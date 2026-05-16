const https  = require('https');
const fs     = require('fs');
const path   = require('path');

// Generate with: openssl req -x509 -newkey rsa:2048 -nodes -out cert.pem -keyout key.pem -days 365
const options = {
  key:  fs.readFileSync('key.pem'),
  cert: fs.readFileSync('cert.pem'),
};

const PORT = parseInt(process.argv[2]) || 8443;
const ROOT = process.argv[3] || '.';

https.createServer(options, (req, res) => {
  const file = path.join(ROOT, req.url === '/' ? 'index.html' : req.url);
  try {
    res.end(fs.readFileSync(file));
  } catch {
    res.writeHead(404); res.end('Not found');
  }
}).listen(PORT, () => console.log(`HTTPS server: https://localhost:${PORT}`));
