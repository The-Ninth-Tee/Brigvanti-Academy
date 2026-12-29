/* Owner only. Needs the GROWTH_STATS_KEY environment variable and the same value in the x-growth-key header. */
import { createHash, timingSafeEqual } from 'node:crypto';
import { adminAuth, db } from '../lib/firebase-admin.mjs';
import { countStats } from '../lib/growth-stats.mjs';

const sha = (s) => createHash('sha256').update(String(s)).digest();

export default async (req) => {
  const key = process.env.GROWTH_STATS_KEY;
  if (!key) return new Response('off', { status: 503 });
  if (!timingSafeEqual(sha(req.headers.get('x-growth-key') || ''), sha(key))) return new Response('Not allowed', { status: 401 });
  const created = [];
  let token;
  do {
    const page = await adminAuth.listUsers(1000, token);
    for (const u of page.users) created.push({ id: u.uid, at: Date.parse(u.metadata.creationTime) });
    token = page.pageToken;
  } while (token);
  const [users, ents, links] = await Promise.all([
    db.collection('users').select('blob').get(),
    db.collection('entitlements').get(),
    db.collection('linkcounts').get(),
  ]);
  const body = countStats({
    created,
    users: users.docs.map((d) => ({ id: d.id, blob: d.data().blob })),
    entitlements: ents.docs.map((d) => ({ id: d.id, ...d.data() })),
    links: Object.fromEntries(links.docs.map((d) => [d.id, d.data()])),
    now: Date.now(),
  });
  return Response.json(body, { headers: { 'Cache-Control': 'no-store' } });
};

export const config = { path: '/api/growth-stats' };
