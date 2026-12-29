// Campaign totals for the owner. Returns counts only: no email, uid, answer or level ever leaves this file.
export const LINKS = { ig: 'instagram', yt: 'youtube' };
export const day = (ms) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Amsterdam' }).format(new Date(ms));

// Link previews and crawlers open the link too. They are not visitors.
export const isBot = (ua) => !ua || /bot|crawl|spider|preview|facebookexternalhit|facebookcatalog|meta-external|whatsapp|slurp|curl|wget|headless/i.test(ua);

export function linkTarget(name) {
  const campaign = name === 'yt' ? 'description' : 'bio';
  return `/?utm_source=${LINKS[name]}&utm_medium=social&utm_campaign=${campaign}`;
}

function scanOf(blob) {
  try {
    const s = JSON.parse(blob);
    const recs = Object.values((s && s.scan) || {});
    return {
      started: recs.some((r) => r && (r.done || r.claimed != null)),
      areas: Object.keys((s && s.domSeen) || {}).length,
    };
  } catch { return { started: false, areas: 0 }; }
}

export function countStats({ created, users, entitlements, links, now }) {
  const company = new Set(entitlements.filter((e) => e.product === 'b2b').map((e) => e.id));
  const own = new Set(created.map((c) => c.id).filter((id) => !company.has(id)));
  const out = {
    asOf: new Date(now).toISOString(),
    accounts: own.size,
    scanStarted: 0, firstAreaWithLevel: 0, allAreasWithLevel: 0,
    plus: { month: 0, year: 0 },
    newAccountsByDay: {}, linkOpensByDay: links,
  };
  for (const u of users) {
    if (!own.has(u.id)) continue;
    const s = scanOf(u.blob);
    if (s.started) out.scanStarted++;
    if (s.areas >= 1) out.firstAreaWithLevel++;
    if (s.areas >= 7) out.allAreasWithLevel++;
  }
  for (const e of entitlements) {
    if (e.product === 'b2c' && e.tier === 'plus' && e.source === 'mollie' && e.validUntil > now && out.plus[e.interval] != null) out.plus[e.interval]++;
  }
  const from = now - 35 * 864e5;
  for (const c of created) if (own.has(c.id) && c.at >= from) { const d = day(c.at); out.newAccountsByDay[d] = (out.newAccountsByDay[d] || 0) + 1; }
  return out;
}
