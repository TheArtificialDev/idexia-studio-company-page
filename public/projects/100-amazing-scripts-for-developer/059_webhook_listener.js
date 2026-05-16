const http = require('http');
const PORT = parseInt(process.argv[2]) || 4567;

const server = http.createServer((req, res) => {
  let body = '';
  req.on('data', chunk => body += chunk);
  req.on('end', () => {
    console.log(`\n[${new Date().toISOString()}] ${req.method} ${req.url}`);
    console.log('Headers:', JSON.stringify(req.headers, null, 2));
    try { console.log('Body:', JSON.stringify(JSON.parse(body), null, 2)); }
    catch { console.log('Body:', body); }
    res.writeHead(200);
    res.end(JSON.stringify({ received: true }));
  });
});

server.listen(PORT, () => console.log(`Webhook listener on :${PORT}`));
