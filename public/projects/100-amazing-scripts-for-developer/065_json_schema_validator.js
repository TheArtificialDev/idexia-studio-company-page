const Ajv = require('ajv');
const fs  = require('fs');
const ajv = new Ajv({ allErrors: true });

const schema = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const data   = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));

const validate = ajv.compile(schema);
const valid    = validate(data);

if (valid) {
  console.log('✓ Valid');
} else {
  validate.errors.forEach(e => {
    console.log(`✗ ${e.instancePath || '/'} → ${e.message}`);
  });
  process.exit(1);
}
