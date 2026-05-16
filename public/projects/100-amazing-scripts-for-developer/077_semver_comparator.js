function parseSemver(v) {
  return v.replace(/^v/, '').split('.').map(Number);
}

function compareSemver(a, b) {
  const pa = parseSemver(a), pb = parseSemver(b);
  for (let i = 0; i < 3; i++) {
    if (pa[i] > pb[i]) return  1;
    if (pa[i] < pb[i]) return -1;
  }
  return 0;
}

const [, , v1, v2] = process.argv;
const result = compareSemver(v1, v2);
const msg = result > 0 ? `${v1} is newer`
          : result < 0 ? `${v2} is newer`
          : 'equal';
console.log(msg);
process.exit(result > 0 ? 0 : 1); // useful for CI conditions
