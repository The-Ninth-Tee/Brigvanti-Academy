// Daily size of the Free cost stop. Counts Free accounts older than 7 days and writes the new stop.
// The gate clamps whatever is written here between FREE_DAILY_EUR_MIN and FREE_DAILY_EUR_MAX, so this
// job can never lift the stop above Robbie's ceiling. Company seats live in their own tenants and are not listed.
import { FREE_STOP, nextFreeStop, periodKeys, resolvePlan } from './coach-caps.mjs';

const DAY = 24 * 3600 * 1000;

export function countFreeAccounts(users, entitlements, now) {
  const oldest = now - FREE_STOP.minAccountAgeDays * DAY;
  return users.filter((u) => u.createdAt > 0 && u.createdAt <= oldest && !u.disabled
    && resolvePlan(entitlements[u.uid] || null, now) === 'free').length;
}

export async function runFreeStop({ store, env = {}, now = Date.now() }) {
  const [users, entitlements, previous] = await Promise.all([store.users(), store.entitlements(), store.current()]);
  const freeAccounts = countFreeAccounts(users, entitlements, now);
  const eur = nextFreeStop(freeAccounts, previous && previous.eur, env);
  const record = { eur, freeAccounts, previousEur: previous ? previous.eur ?? null : null, at: now, day: periodKeys(now).day };
  await store.write(record);
  console.log('[coach-limit]', JSON.stringify(record));
  return record;
}

export function firestoreLimitStore(db, auth) {
  return {
    async users() {
      const out = [];
      let token;
      do {
        const page = await auth.listUsers(1000, token);
        for (const u of page.users) out.push({ uid: u.uid, createdAt: Date.parse(u.metadata.creationTime) || 0, disabled: !!u.disabled });
        token = page.pageToken;
      } while (token);
      return out;
    },
    async entitlements() {
      const snap = await db.collection('entitlements').get();
      return Object.fromEntries(snap.docs.map((d) => [d.id, d.data()]));
    },
    async current() {
      const s = await db.doc('limits/coachFree').get();
      return s.exists ? s.data() : null;
    },
    async write(record) {
      const batch = db.batch();
      batch.set(db.doc('limits/coachFree'), record);
      batch.set(db.doc(`limits/coachFree/days/${record.day}`), record);
      await batch.commit();
    },
  };
}
