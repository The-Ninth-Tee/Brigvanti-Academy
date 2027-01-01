// A push address must belong to a browser push service. Learners write their own device record,
// so without this check the hourly job would send requests to any address someone stored.
const EXACT = new Set([
  'fcm.googleapis.com', // Chrome, Android, Opera, Samsung Internet, Brave
  'android.googleapis.com', // older Chrome subscriptions
  'updates.push.services.mozilla.com', // Firefox
  'web.push.apple.com', // Safari on macOS, iPhone and iPad
]);
const SUFFIX = ['.notify.windows.com']; // Edge and Windows

export function isPushEndpoint(sub) {
  if (!sub || typeof sub.endpoint !== 'string' || sub.endpoint.length > 2048) return false;
  let u;
  try { u = new URL(sub.endpoint); } catch { return false; }
  if (u.protocol !== 'https:' || u.port || u.username || u.password) return false;
  const host = u.hostname.toLowerCase();
  return EXACT.has(host) || SUFFIX.some((s) => host.endsWith(s) && host.length > s.length);
}
