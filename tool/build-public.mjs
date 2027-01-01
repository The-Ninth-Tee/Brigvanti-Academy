// Copies only the files the app serves into dist/, which Netlify publishes.
// Source, tools, tests and rules stay out of the public site.
import { cpSync, existsSync, rmSync, mkdirSync } from 'node:fs';

const PUBLIC = [
  'index.html', 'company.html', 'sw.js', 'push-sw.js', 'manifest.webmanifest',
  '_headers', '_redirects', 'Icons', 'content', 'fonts', 'legal',
];

rmSync('dist', { recursive: true, force: true });
mkdirSync('dist');
for (const item of PUBLIC) {
  if (!existsSync(item)) { console.error(`build-public: ${item} is missing`); process.exit(1); }
  cpSync(item, `dist/${item}`, { recursive: true });
}
rmSync('dist/content/test', { recursive: true, force: true });
console.log(`build-public: copied ${PUBLIC.length} items to dist/`);
