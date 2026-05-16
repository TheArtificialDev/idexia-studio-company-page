const { faker } = require('@faker-js/faker');
const fs = require('fs');

const count = parseInt(process.argv[2]) || 50;
const type  = process.argv[3] || 'users';

const generators = {
  users: () => ({
    id: faker.string.uuid(),
    name: faker.person.fullName(),
    email: faker.internet.email(),
    role: faker.helpers.arrayElement(['admin','user','guest']),
    createdAt: faker.date.past().toISOString(),
  }),
  products: () => ({
    id: faker.string.uuid(),
    name: faker.commerce.productName(),
    price: parseFloat(faker.commerce.price()),
    category: faker.commerce.department(),
    stock: faker.number.int({ min: 0, max: 500 }),
  }),
};

const data = Array.from({ length: count }, generators[type] || generators.users);
fs.writeFileSync(`mock_${type}.json`, JSON.stringify(data, null, 2));
console.log(`Generated ${count} ${type}`);
