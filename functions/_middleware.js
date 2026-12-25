// Cloudflare Pages Function: which of a page's two languages an address gets.
// The build (tools/build/site.py) writes both ahead of time: the English page at
// its own address, the Russian one under /_ru/, served here at ?lang=ru. The
// address alone decides, so a reader and a crawler get the same page. Pages are
// passed on as they are: don't rewrite HTML here.

// Pages that changed address. Here and not in a _redirects file, which
// Cloudflare doesn't apply to requests a function answers (this one answers all).
const MOVED = {
  '/notes/finger-injury': '/notes/rest-alone/',
};

export async function onRequest(context) {
  const url = new URL(context.request.url);
  const moved = MOVED[url.pathname.replace(/\/(index\.html)?$/, '')];
  if (moved) return Response.redirect(url.origin + moved + url.search, 301);
  // /_ru/ is where the build keeps the Russian pages, not an address of the site
  if (/^\/_ru(\/|$)/.test(url.pathname)) {
    return Response.redirect(url.origin + (url.pathname.slice(4) || '/') + '?lang=ru', 301);
  }

  const page = /(\/[^.\/]*|\.html)$/.test(url.pathname);
  const res = page && url.searchParams.get('lang') === 'ru'
    ? await russian(context, url) : await context.next();
  // A returning browser is told "not modified" instead of getting the page again.
  // Cloudflare removes the ETag from HTML after this function, so pages go by the
  // build's time (Last-Modified, written into _headers by the build). Equal, not
  // "older than": after a rollback the live build is the older one.
  const built = res.headers.get('last-modified');
  const asked = context.request.headers;
  const same = page && res.status === 200 && built && !asked.has('if-none-match')
    && asked.get('if-modified-since') === built;
  const out = same ? new Response(null, { status: 304, headers: res.headers }) : new Response(res.body, res);
  // the *.pages.dev address is a duplicate of the real domain: keep it out of search
  if (url.hostname.endsWith('.pages.dev')) out.headers.set('X-Robots-Tag', 'noindex');
  return out;
}

async function russian(context, url) {
  const inside = new URL(url);
  inside.pathname = '/_ru' + url.pathname;
  const res = await context.env.ASSETS.fetch(new Request(inside, context.request));
  const to = res.headers.get('location');   // /english -> /english/, and the like
  if (!to) return res;
  const out = new Response(res.body, res);
  const target = new URL(to, inside);
  out.headers.set('location', target.pathname.replace(/^\/_ru(?=\/)/, '') + (target.search || url.search));
  return out;
}
