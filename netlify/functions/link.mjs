/* Short campaign links. Adds one to a daily total per link and sends the visitor on.
   Stores no IP address, no cookie and no device data. A counting error never blocks the visitor. */
import { FieldValue } from 'firebase-admin/firestore';
import { db } from '../lib/firebase-admin.mjs';
import { LINKS, day, isBot, linkTarget } from '../lib/growth-stats.mjs';

export default async (req) => {
  const name = new URL(req.url).pathname.replace(/\//g, '').toLowerCase();
  if (!Object.hasOwn(LINKS, name)) return new Response('Not found', { status: 404 });
  if (req.method === 'GET' && !isBot(req.headers.get('user-agent'))) {
    const add = db.doc(`linkcounts/${day(Date.now())}`).set({ [name]: FieldValue.increment(1) }, { merge: true })
      .catch((e) => console.warn('[link]', e.message));
    await Promise.race([add, new Promise((r) => setTimeout(r, 1200))]);
  }
  return new Response(null, { status: 302, headers: { Location: linkTarget(name), 'Cache-Control': 'no-store' } });
};

export const config = { path: ['/ig', '/yt'] };
