// Cloudflare Pages Function: one language per page. The static files carry both
// languages (theme.js swaps them in place when they are served as they are:
// the tests, the artifact). Google judges a page's language from its text,
// hidden text included, so here every page goes out in one: Russian at
// ?lang=ru, English anywhere else. The address alone decides, so a reader and
// a crawler get the same page.
//   - the other language's [data-l] block is taken out;
//   - on a Russian page, the [data-en][data-ru] strings and the Telegram links
//     take their Russian value, the <head> takes the Russian twins the page
//     carries, and links to other pages keep ?lang=ru;
//   - <html data-only="en|ru"> tells theme.js the other language isn't here, so
//     the switch opens the other address instead of swapping.
// The response keeps the static file's ETag: a change here that alters the page
// needs a change in the HTML too (a ?v= bump is enough), or a returning browser
// is told its old copy is still good.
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
  if (!type.includes('text/html')) return res;
  if (url.searchParams.get('lang') !== 'ru') {
    return new HTMLRewriter()
      .on('html', { element(e) { e.setAttribute('data-only', 'en'); } })
      .on('[data-l="ru"]', { element(e) { e.remove(); } })
      .transform(res);
  }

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
    .on('html', { element(e) {
      e.setAttribute('lang', 'ru'); e.setAttribute('data-lang', 'ru'); e.setAttribute('data-only', 'ru');
    } })
    .on('[data-l="en"]', { element(e) { e.remove(); } })
    // getAttribute hands back the source text, entities and all, so it goes in
    // as HTML; a "<" can't be markup there, so it is escaped
    .on('[data-en][data-ru]', { element(e) {
      e.setInnerContent(e.getAttribute('data-ru').replace(/</g, '&lt;'), { html: true });
    } })
    .on('[data-href-en][data-href-ru]', { element(e) { e.setAttribute('href', e.getAttribute('data-href-ru')); } })
    .on('a[href^="/"]', { element(e) {
      const m = /^(\/(?:[^/?#.][^?#.]*)?)(#.*)?$/.exec(e.getAttribute('href'));   // a page, not a file or //host
      if (m) e.setAttribute('href', m[1] + '?lang=ru' + (m[2] || ''));
    } })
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
