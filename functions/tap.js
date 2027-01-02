// Cloudflare Pages Function, POST /tap: adds one to the day's total when main.js
// says a message link was tapped or a level test finished. A total is all it
// keeps: never the address, the browser or anything else about who tapped.
// The totals sit in a D1 database, which the Pages project has to have under the
// name TAPS (SITE-PLAN.md, H6). Without it nothing is kept and nothing breaks.

// What main.js may send, and how Igor reads it in the table.
const WHAT = {
  trial: 'Free trial',
  voice: 'Voice message',
  child: 'Photo of a child’s work',
  game: 'Chess game',
  clip: 'Climbing clip',
  result: 'Level test result',
  score: 'Score from a note',
  plain: 'Telegram, no message',
  email: 'Email',
  finished: 'Level test finished',
};

export async function onRequestPost(context) {
  const { request, env } = context;
  const { page, lang, what } = Object(await request.json().catch(() => null));
  // Only what the site itself can say, so a stranger can't fill the table with their own words.
  const ours = Object.hasOwn(WHAT, what) && (lang === 'en' || lang === 'ru') && /^\/([a-z0-9-]+\/)*$/.test(page)
    && (await env.ASSETS.fetch(new Request(new URL(page, request.url), { method: 'HEAD' }))).ok;
  if (!ours) return new Response(null, { status: 400 });

  const kept = add(env.TAPS, new URL(request.url).hostname, [page, lang, WHAT[what]]);
  // The reader is off to Telegram: finish even if their browser has hung up.
  context.waitUntil(kept);
  return new Response(null, { status: await kept ? 204 : 202 });   // 202: heard, but not counted
}

async function add(db, host, row) {
  if (!db) return false;
  // Previews count apart, so that trying one out never adds to the real totals.
  const table = host.endsWith('.pages.dev') ? 'taps_preview' : 'taps';
  const day = new Date().toLocaleDateString('sv-SE', { timeZone: 'Asia/Yerevan' });   // 2027-01-02
  try {
    await db.prepare(`CREATE TABLE IF NOT EXISTS ${table} (day TEXT, page TEXT, language TEXT, what TEXT, total INTEGER,
      PRIMARY KEY (day, page, language, what))`).run();
    await db.prepare(`INSERT INTO ${table} VALUES (?, ?, ?, ?, 1) ON CONFLICT DO UPDATE SET total = total + 1`)
      .bind(day, ...row).run();
    return true;
  } catch (e) {
    console.error('tap not counted:', e.message);
    return false;
  }
}
