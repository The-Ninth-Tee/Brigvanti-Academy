import assert from 'node:assert/strict';
import { countStats, isBot, linkTarget, day } from '../netlify/lib/growth-stats.mjs';
const now = Date.parse('2027-01-10T12:00:00Z'), D = 864e5;
const r = countStats({
  now,
  created: [{ id: 'a', at: now - D }, { id: 'b', at: now - 60 * D }, { id: 'c', at: now - D }, { id: 'co', at: now }],
  users: [
    { id: 'a', blob: JSON.stringify({ email: 'x@y.z', scan: { 'D1.1': { claimed: 1 } }, domSeen: {} }) },
    { id: 'b', blob: JSON.stringify({ scan: { 'D1.1': { done: true } }, domSeen: { D1: 1, D2: 1, D3: 1, D4: 1, D5: 1, D6: 1, D7: 1 } }) },
    { id: 'c', blob: 'broken' }, { id: 'co', blob: JSON.stringify({ scan: { q: { done: true } } }) },
    { id: 'orphan', blob: JSON.stringify({ scan: { q: { done: true } } }) }],
  entitlements: [
    { id: 'b', product: 'b2c', tier: 'plus', source: 'mollie', interval: 'year', validUntil: now + D },
    { id: 'a', product: 'b2c', tier: 'plus', source: 'mollie', interval: 'month', validUntil: now - D },
    { id: 'co', product: 'b2b' }],
  links: { '2027-01-09': { ig: 3 } },
});
assert.equal(r.accounts, 3); assert.equal(r.scanStarted, 2); assert.equal(r.firstAreaWithLevel, 1); assert.equal(r.allAreasWithLevel, 1);
assert.deepEqual(r.plus, { month: 0, year: 1 }); assert.deepEqual(r.newAccountsByDay, { '2027-01-09': 2 });
assert(!/x@y\.z|"a"|orphan/.test(JSON.stringify(r)));
assert(isBot('facebookexternalhit/1.1') && isBot('') && !isBot('Mozilla/5.0 (iPhone) Instagram 400.0'));
assert.equal(linkTarget('ig'), '/?utm_source=instagram&utm_medium=social&utm_campaign=bio');
assert.equal(day(Date.parse('2027-01-09T23:30:00Z')), '2027-01-10');
console.log('growth-stats: all checks pass');
