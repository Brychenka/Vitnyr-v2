/* Runs from <head>, render-blocking on purpose: the theme and language are
   stamped on <html> before first paint, so there is no flash of the wrong pair.
   Everything here degrades safely if localStorage throws (private mode). */
(function () {
  var LANG_KEY = 'vitnyr-lang', THEME_KEY = 'vitnyr-theme';

  /* A refresh opens at the top, not wherever the reader had scrolled to: the
     reveals and the hero entrance are built for a cold start from the top.
     A #hash in the URL still scrolls to its section. Back and Forward are
     the exception: they return the reader to their place. A page restored
     from the back/forward cache keeps it anyway; one the browser has to
     reload (a phone short of memory drops that cache) gets the browser's
     own restore, and main.js shows what sits above the restored place. */
  try {
    if ('scrollRestoration' in history) {
      var navEntry = performance.getEntriesByType && performance.getEntriesByType('navigation')[0];
      history.scrollRestoration = (navEntry && navEntry.type === 'back_forward') ? 'auto' : 'manual';
    }
  } catch (e) {}

  /* Marks the document as script-driven. The reveal animations hide their
     elements only under this class, so if the scripts never arrive the page
     still renders complete. main.js removes it if GSAP failed to load. */
  document.documentElement.classList.add('js');

  /* The masthead mark draws itself once per visit (style.css, .lockup);
     on every later page it is there from the first frame. */
  try { if (sessionStorage.getItem('vitnyr-mark-drawn')) document.documentElement.classList.add('mark-drawn'); } catch (e) {}

  /* The page being left, in a page-to-page view transition: name what
     carries across, the masthead and the current link's underline (which
     slides to the next page's link). style.css names them on the page being
     opened, but Chrome captures the old page without restyling it for the
     transition's type, so here they are named by hand, and unnamed again if
     the page comes back from the back/forward cache: the names belong to
     that one move. */
  function carryNames(on) {
    var m = document.querySelector('.masthead');
    var n = document.querySelector('.tool[aria-current="page"] .tool__now');
    if (m) m.style.viewTransitionName = on ? 'masthead' : '';
    if (n) n.style.viewTransitionName = on ? 'tool-now' : '';
  }
  addEventListener('pageswap', function (e) { if (e.viewTransition) carryNames(true); });
  addEventListener('pageshow', function (e) { if (e.persisted) carryNames(false); });

  function stored(key, a, b) {
    var v = null;
    try { v = localStorage.getItem(key); } catch (e) {}
    return (v === a || v === b) ? v : null;
  }
  function save(key, v) { try { localStorage.setItem(key, v); } catch (e) {} }

  /* The reader's OS setting picks the pair: a dark system opens on charcoal,
     anything else on cream. A choice made with the theme control is stored and
     wins from then on. The attribute is always stamped, so style.css keeps one
     [data-theme="dark"] branch. */
  var darkMQ = null;
  try { darkMQ = window.matchMedia('(prefers-color-scheme: dark)'); } catch (e) {}
  function effectiveTheme() {
    return stored(THEME_KEY, 'light', 'dark') || (darkMQ && darkMQ.matches ? 'dark' : 'light');
  }
  function applyTheme() {
    document.documentElement.setAttribute('data-theme', effectiveTheme());
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', effectiveTheme() === 'light' ? '#EFEBE3' : '#171310');   /* the warm charcoal --bg (style.css) */
    labelTheme();
  }
  function labelTheme() {
    /* One today, in the masthead; a loop, so a page may carry more. */
    var btns = document.querySelectorAll('.themeswitch');
    if (!btns.length) return;
    var next = effectiveTheme() === 'dark' ? 'light' : 'dark';
    var lang = document.documentElement.getAttribute('data-lang') || 'en';
    /* The control is an icon (a disc, half filled, that turns over with the
       theme), so the name and the tooltip carry the language. */
    var names = { en: { light: 'Switch to the light theme', dark: 'Switch to the dark theme' },
                  ru: { light: 'Переключить на светлую тему', dark: 'Переключить на тёмную тему' } };
    var titles = { en: { light: 'Cream', dark: 'Charcoal' },
                   ru: { light: 'Крем',  dark: 'Уголь' } };
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('aria-label', names[lang][next]);
      btns[i].setAttribute('title', titles[lang][next]);
    }
  }

  var lang = new URLSearchParams(location.search).get('lang');
  var asked = lang === 'ru' || lang === 'en';   /* the address names a language */
  if (!asked) {
    lang = stored(LANG_KEY, 'ru', 'en')
        || ((navigator.language || '').toLowerCase().indexOf('ru') === 0 ? 'ru' : 'en');
  }

  /* The live site sends one language per page (functions/_middleware.js) and
     says which in data-only. There the other language is another address: a
     reader whose language differs from a plain address is sent on before
     anything paints, and the switch below opens the other address. An address
     that names its language is never sent on, so this cannot loop. Without
     data-only (the static files, the artifact) the page holds both languages
     and swaps in place. */
  var only = document.documentElement.getAttribute('data-only');
  function langUrl(l) {
    var url = new URL(location.href);
    url.searchParams.set('lang', l);
    return url.href;
  }
  if (only) {
    if (!asked && lang !== only) {
      document.documentElement.style.visibility = 'hidden';
      setTimeout(function () { document.documentElement.style.visibility = ''; }, 3000);   /* if the other page never comes */
      location.replace(langUrl(lang));
    }
    lang = only;
  }

  /* Where the reader is, for the page in the other language: the section under
     the masthead and how far through it (the languages differ in length).
     main.js puts them back there (langPlace). */
  function savePlace(byKey) {
    try {
      var line = document.querySelector('.masthead').getBoundingClientRect().bottom, at = null;
      var secs = document.querySelectorAll('main section[id]');
      for (var i = 0; i < secs.length; i++) {
        var r = secs[i].getBoundingClientRect();
        if (r.height && r.top <= line) at = { id: secs[i].id, part: (line - r.top) / r.height };
      }
      sessionStorage.setItem('vitnyr-lang-place',
        JSON.stringify({ path: location.pathname, at: scrollY > 4 ? at : null, key: byKey }));
    } catch (e) {}
  }
  function twin(attr, ru, l) {
    var en = ru.replace(/-ru$/, '-en'), nodes = document.querySelectorAll('[' + ru + ']');
    for (var i = 0; i < nodes.length; i++) {
      if (!nodes[i].hasAttribute(en)) nodes[i].setAttribute(en, nodes[i].getAttribute(attr));
      nodes[i].setAttribute(attr, nodes[i].getAttribute(l === 'ru' ? ru : en));
    }
  }
  function applyLang(l) {
    var d = document.documentElement;
    d.setAttribute('data-lang', l);
    d.setAttribute('lang', l);
    var nodes = document.querySelectorAll('[data-en][data-ru]');
    for (var i = 0; i < nodes.length; i++) nodes[i].textContent = nodes[i].dataset[l];
    /* The same idea for links whose destination differs per language (the
       Telegram links prefill a message in the reader's language). */
    var hrefNodes = document.querySelectorAll('[data-href-en][data-href-ru]');
    for (var h = 0; h < hrefNodes.length; h++) {
      hrefNodes[h].setAttribute('href', hrefNodes[h].dataset['href' + (l === 'ru' ? 'Ru' : 'En')]);
    }
    /* Words only a screen reader says: a photo's description, a link's or the
       menu's name. The attribute itself is English, its twin is Russian. */
    twin('alt', 'data-alt-ru', l);
    twin('aria-label', 'data-label-ru', l);
    /* One today, in the masthead; a loop, like .themeswitch's. */
    var sws = document.querySelectorAll('.langswitch');
    for (var j = 0; j < sws.length; j++) {
      sws[j].textContent = (l === 'ru') ? 'EN' : 'RU';
      // The name starts with the visible letters, so "click RU" works for
      // speech input (WCAG 2.5.3, label in name).
      sws[j].setAttribute('aria-label', (l === 'ru') ? 'EN, switch to English' : 'RU, переключить на русский');
    }
    labelTheme();
    applyHead(l);
    // the hero lines differ per language, so their masks need re-measuring
    document.dispatchEvent(new CustomEvent('vitnyr:langchange', { detail: l }));
  }

  /* The <head> follows the language too. The HTML carries the English
     title/description with data-head-ru twins and no canonical of its own (a
     static "/" canonical contradicted the ?lang=ru alternate). The live site's
     pages come with theirs, written by the build; anywhere else it is written
     here, self-referencing per language, off the x-default alternate's href,
     the one place the domain lives. */
  var headEn = null;   /* the static English title/description. Their Russian
                          twins are data-head-ru, not data-ru, so applyLang's
                          [data-en][data-ru] textContent loop never touches them */
  function applyHead(l) {
    var t = document.querySelector('title[data-head-ru]');
    var d = document.querySelector('meta[name="description"][data-head-ru]');
    if (!headEn) headEn = { t: t && t.textContent, d: d && d.getAttribute('content') };
    if (t) document.title = l === 'ru' ? t.dataset.headRu : headEn.t;
    if (d) d.setAttribute('content', l === 'ru' ? d.dataset.headRu : headEn.d);
    var base = document.querySelector('link[rel="alternate"][hreflang="x-default"]');
    if (!base) return;
    var c = document.querySelector('link[rel="canonical"]');
    if (!c) { c = document.createElement('link'); c.rel = 'canonical'; document.head.appendChild(c); }
    c.href = base.getAttribute('href') + (l === 'ru' ? '?lang=ru' : '');
  }

  /* Writes ?lang= back into the URL, so a link a Russian reader shares opens
     in Russian. Called only from the switch, never on a plain visit. Wrapped
     because inside the artifact's cross-origin iframe replaceState can
     throw. */
  function syncLangUrl(l) {
    try {
      var url = new URL(location.href);
      url.searchParams.set('lang', l);
      history.replaceState(null, '', url.pathname + url.search + url.hash);
    } catch (e) {}
  }

  document.documentElement.setAttribute('data-lang', lang);
  document.documentElement.setAttribute('lang', lang);
  applyHead(lang);   /* the head tags sit above this script, so they exist already */
  applyTheme();
  /* The OS flips (e.g. an automatic sunset switch) while the page is open:
     follow it, unless the reader has made their own choice. */
  if (darkMQ) {
    var onScheme = function () { if (!stored(THEME_KEY, 'light', 'dark')) applyTheme(); };
    if (darkMQ.addEventListener) darkMQ.addEventListener('change', onScheme);
    else if (darkMQ.addListener) darkMQ.addListener(onScheme);
  }

  /* The wordmark is live SVG text positioned at Lora's own advances, so it must
     never paint in a fallback face. Reveal it only once Lora has actually
     loaded; until then the mark shows alone, which is a sanctioned lockup. */
  if (document.fonts && document.fonts.load) {
    document.fonts.load('600 100px Lora', 'VITNYR')
      .then(function () { document.documentElement.classList.add('lora-ready'); })
      .catch(function () {});
  } else {
    document.documentElement.classList.add('lora-ready');
  }

  document.addEventListener('DOMContentLoaded', function () {
    applyLang(lang);
    applyTheme();

    var langBtns = document.querySelectorAll('.langswitch');
    for (var k = 0; k < langBtns.length; k++) langBtns[k].addEventListener('click', function (e) {
      var next = document.documentElement.getAttribute('data-lang') === 'ru' ? 'en' : 'ru';
      save(LANG_KEY, next);
      if (only) { savePlace(e.detail === 0); location.replace(langUrl(next)); return; }
      lang = next;
      /* The swap itself. main.js may wrap it in a crossfade by installing
         window.__vitnyrLangFade; without it (no main.js, no GSAP, reduced motion)
         the swap runs straight through, instantly. */
      var swap = function () { applyLang(next); syncLangUrl(next); };
      if (typeof window.__vitnyrLangFade === 'function') window.__vitnyrLangFade(swap);
      else swap();
    });
    var ths = document.querySelectorAll('.themeswitch');
    for (var i = 0; i < ths.length; i++) ths[i].addEventListener('click', function () {
      save(THEME_KEY, effectiveTheme() === 'dark' ? 'light' : 'dark');
      applyTheme();
    });
  });
})();
