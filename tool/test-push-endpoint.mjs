// node tool/test-push-endpoint.mjs
import assert from 'node:assert/strict';
import { isPushEndpoint } from '../netlify/lib/push-endpoint.mjs';

const ok = [
  'https://fcm.googleapis.com/fcm/send/abc:APA91b',
  'https://android.googleapis.com/gcm/send/abc',
  'https://updates.push.services.mozilla.com/wpush/v2/gAAAA',
  'https://web.push.apple.com/QGuQyavXutnMH1J2kU',
  'https://wns2-by3p.notify.windows.com/w/?token=BQYAAA',
];
const bad = [
  'http://fcm.googleapis.com/fcm/send/abc',
  'https://fcm.googleapis.com:8443/fcm/send/abc',
  'https://user:pw@fcm.googleapis.com/fcm/send/abc',
  'https://evil.example.com/collect',
  'https://fcm.googleapis.com.evil.example.com/x',
  'https://notify.windows.com/x',
  'https://evilnotify.windows.com.example/x',
  'https://169.254.169.254/latest/meta-data',
  'javascript:alert(1)',
  'not a url',
  'https://fcm.googleapis.com/' + 'a'.repeat(3000),
];
for (const e of ok) assert.equal(isPushEndpoint({ endpoint: e, keys: {} }), true, e);
for (const e of bad) assert.equal(isPushEndpoint({ endpoint: e, keys: {} }), false, e);
for (const s of [null, undefined, {}, { endpoint: 42 }, 'https://fcm.googleapis.com/x']) assert.equal(isPushEndpoint(s), false, String(s));
console.log(`Push address tests passed: ${ok.length} accepted, ${bad.length + 5} refused.`);
