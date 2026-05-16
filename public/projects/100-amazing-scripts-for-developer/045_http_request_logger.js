const http = require('http');
const httpProxy = require('http-proxy');
const proxy = httpProxy.createProxyServer({});

const server = http.createServer((req, res) => {
  const start = Date.now();
  console.log(`→ ${req.method} ${req.url}`);
  req.on('end', () => {
    res.on('finish', () => {
      console.log(`← ${res.statusCode} (${Date.now()-start}ms)`);
    });
  });
  proxy.web(req, res, { target: process.env.TARGET });
});

const PORT = 8888;
server.listen(PORT, () => console.log(`Proxy on :${PORT} → ${process.env.TARGET}`));
