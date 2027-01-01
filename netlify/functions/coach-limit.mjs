// Daily at 23:05 UTC, just after midnight in Amsterdam: sets today's Free cost stop. See lib/coach-limit.mjs.
import { adminAuth, db } from '../lib/firebase-admin.mjs';
import { firestoreLimitStore, runFreeStop } from '../lib/coach-limit.mjs';

export default async () => {
  await runFreeStop({ store: firestoreLimitStore(db, adminAuth), env: process.env });
};

export const config = { schedule: '5 23 * * *' };
