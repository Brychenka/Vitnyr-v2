// Cloudflare Pages Function. Crawlers and link-preview bots (Yandex, Telegram,
// LinkedIn) don't run theme.js, so /?lang=ru would look like the English page.
// For ?lang=ru on any page (/, /english/, /chess/, /climbing/), rewrite the
// <head> to Russian at the edge, from the Russian twins that page itself
// carries. Every other request passes straight through to the static file.
const SITE = 'https://vitnyrcoach.com';

// Pages that changed address. Here and not in a _redirects file, which
// Cloudflare doesn't apply to requests a function answers (this one answers all).
const MOVED = {
  '/notes/finger-injury': '/notes/rest-alone/',
};

export async function onRequest(context) {
  const url = new URL(context.request.url);
  const moved = MOVED[url.pathname.replace(/\/(index\.html)?$/, '')];
  if (moved) return Response.redirect(url.origin + moved + url.search, 301);
  const res = await handle(context, url);
  // the *.pages.dev address is a duplicate of the real domain: keep it out of search
  if (url.hostname.endsWith('.pages.dev')) {
    const out = new Response(res.body, res);
    out.headers.set('X-Robots-Tag', 'noindex');
    return out;
  }
  return res;
}

async function handle(context, url) {
  const res = await context.next();
  const type = res.headers.get('content-type') || '';
  if (url.searchParams.get('lang') !== 'ru' || !type.includes('text/html')) return res;

  const origin = SITE;
  // the page's own path, not always "/"
  const path = url.pathname.replace(/index\.html$/, '');
  const ruUrl = origin + path + '?lang=ru';
  let title = '', desc = '', image = '';

  // pass 1: read the Russian twins the page carries, and its share card
  // (og-english.png -> og-english-ru.png)
  await new HTMLRewriter()
    .on('title[data-head-ru]', { element(e) { title = e.getAttribute('data-head-ru') || ''; } })
    .on('meta[name="description"][data-head-ru]', { element(e) { desc = e.getAttribute('data-head-ru') || ''; } })
    .on('meta[property="og:image"]', { element(e) { image = (e.getAttribute('content') || '').replace(/\.png$/, '-ru.png'); } })
    .transform(res.clone())
    .arrayBuffer();

  const set = (name, value) => ({ element(e) { if (value) e.setAttribute(name, value); } });
  return new HTMLRewriter()
    .on('html', { element(e) { e.setAttribute('lang', 'ru'); e.setAttribute('data-lang', 'ru'); } })
    .on('title', { element(e) { if (title) e.setInnerContent(title); } })
    // the share title: the Russian <title>, as og:description takes the
    // Russian meta description (the English og:title is a shorter line, but
    // no Russian twin of it exists, and inventing one would be new copy)
    .on('meta[property="og:title"]', set('content', title))
    .on('meta[name="twitter:title"]', set('content', title))
    .on('meta[name="description"]', set('content', desc))
    .on('meta[property="og:description"]', set('content', desc))
    .on('meta[name="twitter:description"]', set('content', desc))
    .on('meta[property="og:locale"]', set('content', 'ru_RU'))
    .on('meta[property="og:locale:alternate"]', set('content', 'en_US'))
    .on('meta[property="og:url"]', set('content', ruUrl))
    .on('meta[property="og:image"]', set('content', image))
    .on('meta[name="twitter:image"]', set('content', image))
    .on('head', { element(e) { e.append('<link rel="canonical" href="' + ruUrl + '">', { html: true }); } })
    .transform(res);
}
