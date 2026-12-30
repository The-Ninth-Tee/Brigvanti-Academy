// Refreshes the Firebase sign-in helper files in __/auth/ from the live Firebase project.
// Run: node tool/update-auth-helper.mjs   Then commit the changes, if any.
import { writeFile, readFile } from 'node:fs/promises';
const BASE = 'https://brigvanti-academy.firebaseapp.com/__/auth/';
const FILES = { 'handler.js': 'handler.js', 'experiments.js': 'experiments.js', 'iframe.js': 'iframe.js', 'iframe': 'iframe.html' };
let changed = 0;
for (const [src, dst] of Object.entries(FILES)) {
  const res = await fetch(BASE + src);
  if (!res.ok) throw new Error(`${src}: HTTP ${res.status}`);
  const body = Buffer.from(await res.arrayBuffer());
  const old = await readFile(`__/auth/${dst}`).catch(() => null);
  if (old && old.equals(body)) { console.log(`same     ${dst}`); continue; }
  await writeFile(`__/auth/${dst}`, body); changed++; console.log(`updated  ${dst}`);
}
console.log(changed ? `${changed} file(s) changed. Commit and deploy.` : 'All files are current.');
