const axios = require('axios');

const tests = [
  { url: '/users/1',        method: 'get',  expect: { id: 1 } },
  { url: '/users',          method: 'post', body: { name: 'Alice' }, expect: { name: 'Alice' } },
  { url: '/users/999',      method: 'get',  expectStatus: 404 },
];

const BASE = process.env.API_BASE || 'http://localhost:3000';

async function runTest(t) {
  const r = await axios({ method: t.method, url: BASE + t.url, data: t.body, validateStatus: () => true });
  const pass = t.expectStatus ? r.status === t.expectStatus : Object.entries(t.expect||{}).every(([k,v])=>r.data[k]===v);
  console.log(`${pass?'✓':'✗'} [${r.status}] ${t.method.toUpperCase()} ${t.url}`);
}

Promise.all(tests.map(runTest));
