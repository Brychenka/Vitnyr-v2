/* ============================================================
   Vitnyr motion
   One easing curve (cubic-bezier(.16, 1, .3, 1)) and one reveal rhythm
   (fade and a 24px rise, 0.9s, 0.08s stagger, once). Everything degrades:
   no JS, no GSAP, reduced motion, touch or a background tab all end with
   the same readable page.
   ============================================================ */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- counting taps ----------
     A tap on a Telegram or email link, and a level test finished (test.js says
     when), each add one to the day's total: the page, its language and what the
     link offers (data-tap; the free trial where there is none). Nothing about the
     reader goes with it, and nothing they ticked or wrote. functions/tap.js keeps
     the totals. The link never waits for this, and works the same without it.
     Only on the built site (data-only): nobody is listening anywhere else. */
  function count(what) {
    try {
      navigator.sendBeacon('/tap', JSON.stringify({ page: location.pathname, lang: root.getAttribute('data-only'), what: what }));
    } catch (e) {}
  }
  if (root.hasAttribute('data-only')) {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="https://t.me/"], a[href^="mailto:"]');
      if (a) count(a.getAttribute('data-tap') || (a.protocol === 'mailto:' ? 'email' : a.search ? 'trial' : 'plain'));
    });
    document.addEventListener('vitnyr:finished', function () { count('finished'); });
  }

  // If GSAP didn't arrive, drop the hidden state and stop.
  if (!window.gsap) { root.classList.remove('js'); return; }

  // The guide's curve, as a real GSAP ease so JS and CSS match exactly.
  var EASE = 'power4.out';
  if (window.CustomEase) { CustomEase.create('brand', '.16, 1, .3, 1'); EASE = 'brand'; }

  /* Every animation timing comes from this table, so the page reads as one
     instrument. Scrolling is separate: Lenis's duration and the scrollTo
     calls are scroll physics.
       micro: a thing appearing or disappearing outright
       state: a hover, a magnet, a theme settling (--t in the sheet)
       hero:  the slow one, a turn of the chain
     The reveal's and the headline's own 0.9s live in the stylesheet. */
  var D = { micro: 0.3, state: 0.6, hero: 0.9 };
  var STAGGER = 0.08;

  /* ---------- first-frame gate ----------
     A tab that loads hidden has rAF suspended, so tweens would sit at their
     from-state. Nothing time-based starts until a frame has rendered; rAF
     itself is the test, because it is what the tweens need. */
  function whenRendering(fn) { requestAnimationFrame(function () { fn(); }); }

  // A name for an icon-only button: hidden words, not aria-label, so theme.js
  // changes them with the language like any other [data-en].
  function hiddenWords(en, ru) {
    var s = words(en, ru);
    s.className = 'vh';
    return s;
  }
  function words(en, ru) {
    var s = document.createElement('span');
    s.setAttribute('data-en', en);
    s.setAttribute('data-ru', ru);
    s.textContent = root.getAttribute('data-lang') === 'ru' ? ru : en;
    return s;
  }

  /* ---------- smooth scroll ---------- */
  var lenis = null;
  if (window.Lenis && !reduce) {
    lenis = new Lenis({ duration: 1.1, smoothWheel: true });
    window.__lenis = lenis;   // handle for debugging / disabling smooth scroll
    gsap.ticker.lagSmoothing(0);
    /* Lenis is ticked only while it is easing a scroll. Ticked all the time, it
       woke the page on every frame for the whole visit (on a phone for nothing:
       touch scrolls natively) and kept GSAP's ticker, which sleeps when nobody
       listens, from ever stopping. Every eased scroll starts in scrollTo, the
       wheel's too. */
    var easing = false;
    var easeScroll = function (time) {
      lenis.raf(time * 1000);
      if (!lenis.isSmooth) { easing = false; gsap.ticker.remove(easeScroll); }
    };
    var ease = lenis.scrollTo;
    lenis.scrollTo = function () {
      ease.apply(lenis, arguments);
      if (!lenis.isSmooth || easing) return;
      easing = true;
      lenis.time = 0;                      // the clock starts now, not at the last scroll
      gsap.ticker.add(easeScroll);
    };
  }

  // Drives the masthead's opaque ground — see .is-scrolled in the stylesheet.
  function setStuck(y) { root.classList.toggle('is-scrolled', y > 4); }

  /* The progress hairline rides the same scroll source. trackProgress scales
     .progress off document depth and flips .past-origin once the reader
     crosses the ink switch, so the rule crossfades from specimen to target
     (the CSS owns the crossfade; this only picks the side). */
  var progressEl = document.querySelector('.progress');
  // The switch sits at #who on a discipline page and at the mark (#origin) on
  // home: where the page stops explaining and starts sending people on.
  var INK_SWITCH_EL = document.getElementById('who') || document.getElementById('origin');
  var inkSwitchY = 0;
  function scrollPos() { return lenis ? lenis.scroll : (window.scrollY || 0); }
  /* While the photo view is open it is what scrolls, and the masthead above it
     follows it: `scroller` is the view then, null otherwise (followScroller,
     called by initCollageView). Its ink switch is the doors at its end. */
  var scroller = null;
  function readPos() { return scroller ? scroller.scrollTop : scrollPos(); }
  function scrollMax() {
    return Math.max(0, scroller ? scroller.scrollHeight - scroller.clientHeight
      : root.scrollHeight - window.innerHeight);
  }
  function inkSwitchEl() { return scroller ? scroller.querySelector('.view__end') : INK_SWITCH_EL; }
  function measureInkSwitch() {
    var el = inkSwitchEl();
    if (el) inkSwitchY = el.getBoundingClientRect().top + readPos();
  }
  function trackProgress(y) {
    if (!progressEl) return;
    var max = scrollMax();
    var p = max > 0 ? Math.min(1, Math.max(0, y / max)) : 0;
    progressEl.style.setProperty('--progress', p.toFixed(4));
    // The end of the page is always past it, however short its last part is.
    if (inkSwitchEl()) root.classList.toggle('past-origin', y + window.innerHeight * 0.5 >= inkSwitchY || (max > 0 && y >= max - 1));
  }
  /* Phone masthead (upright or on its side), out of the way while reading: scroll down past 120px and
     the bar slides up (.mast-hidden, its own transform); any scroll up brings
     it back. Never hidden near the top, while focus is inside it, or during a
     jump from an in-page link (navLock, set by jumpTo()), since hiding mid-jump would leave headerHeight()'s offset
     as an empty band over the destination. */
  var mastEl = document.querySelector('.masthead');
  var phoneMast = window.matchMedia('(max-width: 680px), (max-height: 480px) and (pointer: coarse)');
  var navLock = false, lastY = 0, downRun = 0, upRun = 0;
  function showMast() { root.classList.remove('mast-hidden'); downRun = 0; upRun = 0; }
  function releaseNav() { navLock = false; showMast(); }
  function trackMast(y) {
    y = Math.min(scrollMax(), Math.max(0, y));          // iOS bounce must not flip it
    var dy = y - lastY;
    lastY = y;
    if (!mastEl || !phoneMast.matches || navLock || y <= 120 ||
        mastEl.contains(document.activeElement)) { showMast(); return; }
    // Runs, not single deltas: Lenis reports a smoothed scroll a few px per
    // frame, so one frame's delta almost never clears a threshold on its own.
    if (dy < 0) {
      downRun = 0; upRun -= dy;
      if (upRun >= 4) showMast();
    } else if (dy > 0) {
      upRun = 0; downRun += dy;
      if (downRun >= 8) root.classList.add('mast-hidden');
    }
  }
  if (mastEl) mastEl.addEventListener('focusin', showMast);
  function onScroll(y) { setStuck(y); trackProgress(y); trackMast(y); }
  function followScroller(el) {
    scroller = el;
    measureInkSwitch();
    lastY = readPos();   // a change of scroller is not a scroll: the phone bar stays put
    showMast();
    onScroll(lastY);
  }

  if (lenis) lenis.on('scroll', function (e) { if (!scroller) onScroll(e.scroll); });
  else window.addEventListener('scroll', function () { if (!scroller) onScroll(window.scrollY); }, { passive: true });
  measureInkSwitch();
  onScroll(readPos());
  window.addEventListener('resize', function () { measureInkSwitch(); onScroll(readPos()); }, { passive: true });
  document.addEventListener('vitnyr:langchange', function () {
    requestAnimationFrame(function () { measureInkSwitch(); onScroll(readPos()); });
  });

  /* Every in-page destination lands clear of the fixed masthead. CSS
     scroll-margin-top covers the browser's own fragment jumps; Lenis ignores
     it, so Lenis jumps pass the same clearance as a negative offset, measured
     off the masthead's rendered height. */
  function headerHeight() {
    var el = document.querySelector('.masthead');
    return el ? el.getBoundingClientRect().height : 0;
  }

  // In-page links go through Lenis so the easing stays consistent. Links that
  // JS builds later (the pick status) use jumpTo() too.
  function jumpTo(target) {
    navLock = true;
    showMast();
    if (lenis) lenis.scrollTo(target, { offset: -headerHeight(), duration: 1.2, onComplete: releaseNav });
    else { target.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }); setTimeout(releaseNav, 900); }
    /* Scrolling is not navigating. preventDefault also cancels the focus move
       the browser would have made, which for the skip link is the entire
       point of the link — a keyboard user would land back in the masthead. */
    if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1');
    target.focus({ preventScroll: true });
  }
  // Delegated, because the level test writes its links as it goes.
  document.addEventListener('click', function (e) {
    var a = !e.defaultPrevented && e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    if (a.hasAttribute('data-collage-open')) return;   // the collage router owns this one
    if (a.hasAttribute('data-collage-link')) return;   // and these
    if (a.hasAttribute('data-collage-jump')) return;   // and the view's own contents line
    if (scroller) return;   // the photo view is open: initCollageView takes the masthead's two
    var id = a.getAttribute('href');
    if (!id || id === '#') return;
    var target = document.querySelector(id);
    if (!target) return;
    e.preventDefault();
    jumpTo(target);
  });

  /* ---------- the reader's place across a language switch ----------
     On the live site the other language is another page (theme.js, savePlace),
     and a page opens at its top. Put the reader back in the section they were
     reading, and a keyboard reader back on the switch. Again on load, after
     the browser's own jump to a #hash. Not under the photo view. */
  var langPlace = (function () {
    try {
      var p = JSON.parse(sessionStorage.getItem('vitnyr-lang-place'));
      sessionStorage.removeItem('vitnyr-lang-place');
      if (!p || p.path !== location.pathname) return null;
      var sw = document.querySelector('.langswitch');
      if (p.key && sw) sw.focus({ preventScroll: true });
      return location.hash === '#collage' ? null : p.at;
    } catch (e) { return null; }
  })();
  function toLangPlace() {
    var sec = document.getElementById(langPlace.id);
    if (!sec) return;
    var r = sec.getBoundingClientRect();
    var y = Math.max(0, Math.round(window.scrollY + r.top + r.height * langPlace.part - headerHeight()));
    if (lenis) lenis.scrollTo(y, { immediate: true, force: true });
    else window.scrollTo(0, y);
  }
  if (langPlace) {
    toLangPlace();
    if (location.hash) window.addEventListener('load', toLangPlace);
  }

  /* The collage view is routing, not motion — it has to work under reduced
     motion and with GSAP present but Lenis off, so it is wired before the
     reduced-motion path returns. */
  initCollageView();
  initWhoRows();
  initChain();            // §03 on English, chess and climbing: the rows as a ring of links, a control
  initDock();
  initSent();
  initTestCard();
  initFoot();             // a clock and a focus fix, not motion
  initSpecimenPermalinks();
  initFigureZoom();       // a note's figures, full screen
  initMethodCards();      // same: no motion, only keyboard reach for the sideways row
  initEarTest();          // an affordance, not motion
  initDecisions();        // chess §01: answer buttons, a control
  initWallSwitch();       // climbing §01: the mistake / the fix, a control
  initOriginals();        // a translated review's switch, a control

  /* ---------- reduced motion: show the finished state and stop ---------- */
  if (reduce) {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('is-in'); });
    root.classList.add('hero-done');
    // Reduced motion drops the animation, not the content: the mark's hover
    // and focus still work (initOrigin gates its own idle hint).
    initOrigin();
    return;
  }

  /* ---------- language crossfade ----------
     theme.js swaps the language inside its own click handler, so it calls
     window.__vitnyrLangFade with the swap as a callback when one exists, and
     runs the swap bare otherwise (no main.js, no GSAP, reduced motion: an
     instant switch). Installed past the reduced-motion return, so it exists
     only when motion is allowed. The swap runs at once, then #app is cut to
     transparent and fades back over D.state. */
  var appEl = document.getElementById('app');
  if (appEl) {
    var langFadeTween = null;
    window.__vitnyrLangFade = function (swap) {
      swap();                                   // always, first thing
      if (langFadeTween) langFadeTween.kill();  // no stacked opacity tweens
      langFadeTween = gsap.fromTo(appEl, { opacity: 0 },
        { opacity: 1, duration: D.state, ease: EASE,
          onComplete: function () { langFadeTween = null; } });
    };
  }

  /* ---------- hero: when the headline has landed ----------
     The lines rise by themselves, in CSS, from the first paint (.line__inner
     in style.css). This only says when they are in: .hero-done, and the event
     the home mark waits for (initOrigin). Asked again after a language switch
     in place, which starts the other language's lines. */
  var heroRun = 0;
  function watchHero() {
    var run = ++heroRun, rising = [];
    root.classList.remove('hero-done');
    document.querySelectorAll('.line__inner').forEach(function (el) {
      if (el.getAnimations) el.getAnimations().forEach(function (a) { rising.push(a.finished); });
    });
    function landed() {
      if (run !== heroRun) return;   // a newer switch took over
      root.classList.add('hero-done');
      document.dispatchEvent(new CustomEvent('vitnyr:heroin'));
    }
    Promise.all(rising).then(landed, landed);
  }

  /* ---------- the reveal rhythm ----------
     One pattern for the whole page: 24px rise and fade, 0.9s, the brand
     curve, staggered 0.08s, fired once when the element itself is 20% into
     view. Observed per element, not per section, so items far below the fold
     haven't finished before they are seen. */
  var REVEAL_CAP = 4;   // past four beats a stagger reads as lag, so the count restarts

  // The one place a batch of .reveal targets becomes a staggered entrance,
  // shared with the collage view's observer (armCollageReveals).
  function fireReveals(entries, io) {
    var shown = [];
    entries.forEach(function (e) { if (e.isIntersecting) shown.push(e); });
    if (!shown.length) return;
    // Ordered by where they sit, not by DOM order or callback order, so a
    // stagger always runs top-to-bottom on screen.
    shown.sort(function (a, b) { return a.boundingClientRect.top - b.boundingClientRect.top; });
    shown.forEach(function (entry, i) {
      var el = entry.target;
      el.style.setProperty('--d', ((i % (REVEAL_CAP + 1)) * STAGGER).toFixed(2) + 's');
      el.classList.add('is-in');
      io.unobserve(el);
    });
  }

  function buildReveals() {
    // Collage tiles are .reveal too, but in a hidden fixed view the page's
    // observer would fire them all at load. They ship .is-in and get their own
    // observer on first open (armCollageReveals).
    var items = [];
    document.querySelectorAll('.reveal').forEach(function (el) {
      if (!el.closest('#collage')) items.push(el);
    });
    if (!('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('is-in'); });
      return;
    }
    // The hero is on screen at load, so it gets its own observer against the
    // true viewport; the -20% margin is for everything below it (on the hero it
    // cut a dead band where .scrollcue lives). A notes shelf's list starts on
    // the first screen too, so it goes with the hero: against the -20% line its
    // first rows stayed blank until a scroll.
    var hero = [], rest = [];
    items.forEach(function (el) {
      // The mark stays in `items` (so a no-IO browser force-shows it), but its
      // .is-in is sequenced after the hero by initOrigin(), not fired here.
      if (el.classList.contains('origin__mark')) return;
      (el.closest('.hero, .sec--ledger') ? hero : rest).push(el);
    });

    var io = new IntersectionObserver(function (entries) { fireReveals(entries, io); },
      { rootMargin: '0px 0px -20% 0px', threshold: 0 });
    // Twins in the language that isn't showing are display:none, so the
    // observer never reports them and they don't eat stagger beats. They stay
    // observed, and fire correctly if the reader switches language.
    rest.forEach(function (el) { io.observe(el); });

    var heroIo = new IntersectionObserver(function (entries) { fireReveals(entries, heroIo); },
      { rootMargin: '0px', threshold: 0 });
    hero.forEach(function (el) { heroIo.observe(el); });

    // Back or Forward into a page the browser had to reload: theme.js lets
    // the browser restore the reader's place, which lands after this runs
    // (by the first scroll event, or by load). Everything above that place
    // is shown as it stands; only what is still ahead of the reader rises.
    // The same after a language switch, which puts the reader back (langPlace).
    var nav = performance.getEntriesByType ? performance.getEntriesByType('navigation')[0] : null;
    if (langPlace || (nav && nav.type === 'back_forward')) {
      var showAbove = function () {
        rest.forEach(function (el) {
          if (el.getBoundingClientRect().bottom <= 0) { el.classList.add('is-in'); io.unobserve(el); }
        });
      };
      window.addEventListener('scroll', showAbove, { passive: true, once: true });
      window.addEventListener('load', showAbove);
    }
  }

  /* The collage tiles run the page's reveal rhythm off the view's own
     overflow: auto root, wired on first open (until then the view is fixed and
     hidden, and a viewport observer would burn the whole entrance). Tiles
     ship .is-in; this strips it so the observer can stagger them in. Once. */
  /* The figures ship data-src/data-srcset, inert to the browser's loader, so
     a hidden view doesn't download every photo on page load (native lazy
     loading treats a fixed panel over the viewport as near enough to fetch).
     Promoted to real attributes here, on first open; a <noscript> copy keeps
     the no-JS page whole. */
  var collageImagesPromoted = false;
  function promoteCollageImages(view) {
    if (collageImagesPromoted) return;
    collageImagesPromoted = true;
    // the WebP <source> first, so the browser picks from it when the img's
    // src lands
    view.querySelectorAll('source[data-srcset]').forEach(function (s) {
      s.srcset = s.dataset.srcset;
      s.removeAttribute('data-srcset');
    });
    view.querySelectorAll('img[data-src]').forEach(function (img) {
      if (img.dataset.srcset) img.srcset = img.dataset.srcset;
      img.src = img.dataset.src;
      img.removeAttribute('data-src');
      img.removeAttribute('data-srcset');
    });
  }

  var collageRevealsArmed = false;
  function armCollageReveals(view) {
    if (collageRevealsArmed) return;
    collageRevealsArmed = true;
    var tiles = view.querySelectorAll('.reveal');
    if (reduce || !('IntersectionObserver' in window)) return;   // leave them .is-in
    tiles.forEach(function (el) {
      el.classList.remove('is-in');
      el.style.removeProperty('--d');
    });
    var io = new IntersectionObserver(function (entries) { fireReveals(entries, io); },
      { root: view, rootMargin: '0px 0px -10% 0px', threshold: 0 });
    tiles.forEach(function (el) { io.observe(el); });
    armFailsafe();   // belt-and-braces: force-show any tile the observer misses
  }

  /* ---------- collage lightbox ----------
     Click a tile to enlarge it. The per-tile <button> and the dialog are
     built here at runtime, so the no-JS document keeps plain <figure>s.
     Routing stays outside location.hash: Escape closes the lightbox, closing
     returns focus to the tile that opened it, and browser Back still closes
     the whole #collage view. */
  var lightboxOpen = false;
  var lightboxArmed = false;
  var closeLightbox = function () {};   // the real one once the lightbox is built
  function initCollageLightbox(view) {
    if (lightboxArmed) return;
    lightboxArmed = true;

    var figures = Array.prototype.slice.call(view.querySelectorAll('.collage figure'));
    if (!figures.length) return;

    var body = view.querySelector('.view__body');
    var canInert = 'inert' in HTMLElement.prototype;

    var box = document.createElement('div');
    box.className = 'lightbox';
    box.hidden = true;
    box.tabIndex = -1;
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-labelledby', 'lightbox-caption');

    var media = document.createElement('div');
    media.className = 'lightbox__media';
    var img = document.createElement('img');
    img.className = 'lightbox__img';
    img.decoding = 'async';
    media.appendChild(img);

    var caption = document.createElement('p');
    caption.className = 'lightbox__caption';
    caption.id = 'lightbox-caption';

    // The count rides in the caption's row, before it, in the same mono as the
    // plates' numbers (02 / 15): at the top of the screen it sat on tall photos.
    var meta = document.createElement('div');
    meta.className = 'lightbox__meta';
    var count = document.createElement('span');
    count.className = 'lightbox__count';
    count.setAttribute('aria-hidden', 'true');
    meta.appendChild(count);
    meta.appendChild(caption);

    // Icon-only controls, named in both languages.
    function iconButton(cls, en, ru, path) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = cls;
      b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + path + '</svg>';
      b.appendChild(hiddenWords(en, ru));
      return b;
    }
    var closeBtn = iconButton('lightbox__close', 'Close', 'Закрыть',
      '<path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>');
    var prevBtn = iconButton('lightbox__prev', 'Previous photograph', 'Предыдущая фотография',
      '<path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>');
    var nextBtn = iconButton('lightbox__next', 'Next photograph', 'Следующая фотография',
      '<path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>');

    box.appendChild(closeBtn);
    box.appendChild(prevBtn);
    box.appendChild(media);
    box.appendChild(nextBtn);
    box.appendChild(meta);
    view.appendChild(box);

    var index = 0;
    var returnFocusTo = null;
    function isRu() { return root.getAttribute('data-lang') === 'ru'; }
    function pad2(n) { return (n < 10 ? '0' : '') + n; }

    // Re-run on open and on every prev/next step; theme.js's applyLang() does
    // the language.
    function render() {
      var fig = figures[index];
      var srcImg = fig.querySelector('img');
      // The words live on the caption's [data-en] span; the plate number
      // beside them is not part of the caption read out or shown here.
      var cap = fig.querySelector('figcaption [data-en]') || fig.querySelector('figcaption');
      // The lightbox is a plain <img>: it takes the WebP widths when the
      // tile is showing a WebP (so the browser has it), else the JPEG ones.
      var srcSource = fig.querySelector('source');
      var shown = (srcImg && (srcImg.currentSrc || srcImg.src)) || '';
      img.src = shown;
      img.srcset = (srcSource && /\.webp$/.test(shown)) ? srcSource.srcset
        : ((srcImg && srcImg.srcset) || '');
      img.sizes = '100vw';
      img.alt = (srcImg && srcImg.alt) || '';
      // a tile with a print of its own keeps it here ('' clears the last one's)
      img.style.setProperty('--lightbox-filter', fig.style.getPropertyValue('--collage-filter'));
      var en = cap ? (cap.getAttribute('data-en') || '') : '';
      var ru = cap ? (cap.getAttribute('data-ru') || '') : '';
      caption.setAttribute('data-en', en);
      caption.setAttribute('data-ru', ru);
      caption.textContent = isRu() ? ru : en;
      count.textContent = pad2(index + 1) + ' / ' + pad2(figures.length);
    }

    // Open/close motion is additive: with GSAP absent or reduced motion, open()
    // just flips `hidden`. canAnimate is re-checked on every call, and
    // killBoxTween stops a double-click stacking two tweens.
    function canAnimate() { return !reduce && window.gsap; }
    var boxTween = null;
    function killBoxTween() { if (boxTween) { boxTween.kill(); boxTween = null; } }

    /* The photo grows out of its tile (2026-12-06): a same-document View
       Transition with the tile's <img> and the lightbox's sharing one name,
       the tile's before the call and the lightbox's inside the update, both
       cleared once it settles. The rest of the screen does the route's own
       fade-through. Off under reduced motion, without the API and in a hidden
       tab, where the GSAP entrance below runs instead (or nothing). Only the
       way in: close stays synchronous (see close()). The update callback is
       deferred by the API; a 100ms failsafe runs it directly if it never
       comes, the same pattern as the view's own route. */
    var PHOTO_NAME = 'lightbox-photo';
    function canMorph(opener) {
      return typeof document.startViewTransition === 'function' && !reduce
        && document.visibilityState === 'visible'
        && opener && opener.querySelector('img');
    }
    function open(i, opener) {
      if (canMorph(opener) && !lightboxOpen) {
        var tileImg = opener.querySelector('img');
        var done = false;
        var update = function () {
          if (done) return;
          done = true;
          tileImg.style.viewTransitionName = '';
          img.style.viewTransitionName = PHOTO_NAME;
          openNow(i, opener, true);
        };
        lightboxOpen = true;   // a second click before the update lands is a no-op
        tileImg.style.viewTransitionName = PHOTO_NAME;
        var t;
        try { t = document.startViewTransition(update); }
        catch (err) { tileImg.style.viewTransitionName = ''; update(); return; }
        // On touch the colour develops once the photo has landed: the tile
        // is grey, and colour mid-flight read as a jump.
        var release = function () {
          img.style.viewTransitionName = ''; tileImg.style.viewTransitionName = '';
          if (!finePointer && lightboxOpen) box.classList.add('is-colour');
        };
        t.finished.then(release, release);
        setTimeout(update, 100);
        return;
      }
      openNow(i, opener, false);
    }
    function openNow(i, opener, morphed) {
      index = i;
      returnFocusTo = opener;
      lightboxOpen = true;
      render();
      box.hidden = false;
      root.classList.add('lightbox-open');
      // Touch has no hover, so the colour reveal fires here on open and clears on
      // close.
      if (!finePointer && !morphed) box.classList.add('is-colour');
      if (canInert) {
        if (mastEl) mastEl.inert = true;
        if (body) body.inert = true;
      }
      box.focus({ preventScroll: true });

      if (canAnimate() && !morphed) {
        killBoxTween();
        // The photo grows from where its tile sat, so it reads as the photo
        // answering the click. transform-origin is relative to media's own box, so
        // the opener's rect is measured against media's rect after box.hidden
        // flips.
        var mediaRect = media.getBoundingClientRect();
        var openerRect = opener ? opener.getBoundingClientRect() : null;
        if (openerRect && mediaRect.width && mediaRect.height) {
          var ox = (openerRect.left + openerRect.width / 2) - mediaRect.left;
          var oy = (openerRect.top + openerRect.height / 2) - mediaRect.top;
          media.style.transformOrigin = ox + 'px ' + oy + 'px';
        } else {
          media.style.transformOrigin = '50% 50%';
        }
        gsap.set(box, { opacity: 0 });
        gsap.set(media, { opacity: 0, scale: 0.88 });
        boxTween = gsap.timeline({ onComplete: function () { boxTween = null; } })
          .to(box, { opacity: 1, duration: D.micro, ease: EASE }, 0)
          .to(media, { opacity: 1, scale: 1, duration: D.state, ease: EASE }, 0);
      }
    }
    // Close stays synchronous: Escape and the buttons read `hidden` and the
    // focus back at once, and a keyboard user tabbing right after Escape must
    // land on reachable content. Only the entrance animates.
    function close() {
      if (!lightboxOpen) return;
      lightboxOpen = false;
      killBoxTween();
      box.hidden = true;
      box.classList.remove('is-colour');
      root.classList.remove('lightbox-open');
      if (canInert) {
        if (mastEl) mastEl.inert = false;
        if (body) body.inert = false;
      }
      if (returnFocusTo && returnFocusTo.focus) returnFocusTo.focus({ preventScroll: true });
    }
    closeLightbox = close;
    function step(delta) {
      index = (index + delta + figures.length) % figures.length;
      if (canAnimate()) {
        gsap.fromTo(img, { opacity: 0 }, { opacity: 1, duration: D.micro, ease: EASE });
      }
      render();
    }

    // Wraps each figure's .collage__slot in a real button, so click, Enter and
    // Space work natively. Prev/next follow the flat figure order.
    figures.forEach(function (fig, i) {
      var slot = fig.querySelector('.collage__slot');
      var cap = fig.querySelector('figcaption');
      if (!slot) return;
      var trigger = document.createElement('button');
      trigger.type = 'button';
      trigger.className = 'collage__trigger';
      if (cap) {
        if (!cap.id) cap.id = 'collage-cap-' + i;
        trigger.setAttribute('aria-labelledby', cap.id);
      }
      fig.insertBefore(trigger, slot);
      trigger.appendChild(slot);
      trigger.addEventListener('click', function () { open(i, trigger); });
    });

    closeBtn.addEventListener('click', close);
    prevBtn.addEventListener('click', function () { step(-1); });
    nextBtn.addEventListener('click', function () { step(1); });

    // Swipe, touch only: sideways for the next or previous photo, down to
    // close. The photo does not follow the finger; a step uses the same
    // crossfade as the arrows. A second finger (a pinch) cancels the gesture.
    // .lightbox has touch-action: pinch-zoom, so a pan never turns into a
    // pointercancel before the finger lifts.
    var swipe = null;
    box.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'touch') return;
      swipe = swipe ? { pinch: true } : { x: e.clientX, y: e.clientY, id: e.pointerId };
    });
    box.addEventListener('pointerup', function (e) {
      if (!swipe || e.pointerType !== 'touch') return;
      var s = swipe;
      swipe = null;
      if (s.pinch || s.id !== e.pointerId) return;
      var dx = e.clientX - s.x, dy = e.clientY - s.y;
      var ax = Math.abs(dx), ay = Math.abs(dy);
      if (ax >= 40 && ax > ay * 1.5) step(dx < 0 ? 1 : -1);
      else if (dy >= 80 && ay > ax * 1.5) close();
    });
    box.addEventListener('pointercancel', function () { swipe = null; });

    document.addEventListener('keydown', function (e) {
      if (!lightboxOpen) return;
      if (e.key === 'Escape' || e.key === 'Esc') { e.preventDefault(); close(); }
      else if (e.key === 'ArrowLeft') { step(-1); }
      else if (e.key === 'ArrowRight') { step(1); }
    });
  }

  /* ---------- origin: interactive mark ----------
     Home page only. The mark's three strokes and the three doors below it
     are links to the discipline pages. Hovering or focusing either one
     lights that stroke, shows its sigil and lights its door; leaving puts
     the mark back to rest (all three strokes at full ink). */
  function initOrigin() {
    var mark = document.querySelector('.origin__mark');
    if (!mark) return;
    var hits = document.querySelectorAll('.origin__hit');
    if (!hits.length) return;
    var parts = mark.querySelectorAll('.glyph__part');
    var sigils = mark.querySelectorAll('.origin__sigil');
    var doors = document.querySelectorAll('.door');
    var idleTl = null;
    // Set by any real hover or focus. The idle hint checks it on every step
    // as well as being killed, because a step already queued for this frame
    // can still fire after .kill().
    var engaged = false;

    // The strokes and sigils only; the idle hint uses this on its own.
    function paintGlyph(name) {
      parts.forEach(function (el) {
        var on = el.dataset.discipline === name;
        el.classList.toggle('is-active', on);
        el.classList.toggle('is-dim', !!name && !on);
      });
      sigils.forEach(function (el) {
        el.classList.toggle('is-preview', el.dataset.discipline === name);
      });
    }
    function endIdle() {
      if (idleTl) { idleTl.kill(); idleTl = null; }
    }
    function preview(name) {
      engaged = true;
      // a reader who tabs in before the draw-in has started must not land
      // on an invisible control
      mark.classList.add('is-in');
      endIdle();
      paintGlyph(name);
      doors.forEach(function (el) {
        el.classList.toggle('is-active', el.dataset.discipline === name);
      });
    }
    function wire(el) {
      var name = el.dataset.discipline;
      el.addEventListener('focus', function () { preview(name); });
      el.addEventListener('blur', function () { preview(null); });
      if (finePointer) {
        el.addEventListener('pointerenter', function () { preview(name); });
        el.addEventListener('pointerleave', function () { preview(null); });
      }
    }
    hits.forEach(wire);
    doors.forEach(wire);

    // One-shot hint when the section first scrolls into view: the strokes
    // light in turn (each with its sigil), then the mark comes back to rest.
    // It never touches the doors. Skipped under reduced motion.
    if (reduce || !('IntersectionObserver' in window)) return;
    // The draw-in (~0.9s of CSS, keyed off .is-in) finishes before the hint
    // starts, so the two never drive the same strokes in one frame.
    var DRAW_HOLD = 1.0;
    // The mark waits for the hero to land (the vitnyr:heroin event), with a
    // fixed fallback in case that one-time event fired before the mark was
    // seen.
    var HERO_WAIT_MS = 1800;
    function drawThenHint() {
      if (engaged || mark.classList.contains('is-in')) return;
      mark.classList.add('is-in');
      var tl = gsap.timeline({
        delay: DRAW_HOLD,
        onComplete: function () {
          idleTl = null;
          if (!engaged) paintGlyph(null);
        }
      });
      ['english', 'chess', 'climbing'].forEach(function (name) {
        tl.call(function () { if (!engaged) paintGlyph(name); }).to({}, { duration: 1 });
      });
      idleTl = tl;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        io.unobserve(entry.target);
        if (engaged) return;
        if (root.classList.contains('hero-done')) { drawThenHint(); return; }
        var fallback = setTimeout(drawThenHint, HERO_WAIT_MS);
        document.addEventListener('vitnyr:heroin', function () {
          clearTimeout(fallback);
          drawThenHint();
        }, { once: true });
      });
    }, { threshold: 0.4 });
    io.observe(mark);
  }

  /* ---------- pointer: the dot ----------
     On a fine pointer one dot is the cursor (cursor: none is page-wide under
     .has-cursor). It never changes size; its one signal is colour, easing to
     an accent over a control (the colours live in the stylesheet). The
     magnetic pull lives in initMagnetic(), on non-text controls only. */
  function initCursor() {
    if (!finePointer) return;
    var el = document.querySelector('.cursor');
    if (!el) return;

    var setX = gsap.quickSetter(el, 'x', 'px');
    var setY = gsap.quickSetter(el, 'y', 'px');
    var mx = 0, my = 0, cx = 0, cy = 0;
    var shown = false, running = false;

    // The trail is Igor's choice: it was removed on 2026-12-18 after visitors
    // called the cursor slow, then brought back at Igor's word the next day.
    // The lerp is the whole effect, so it writes straight to the transform.
    // A quickTo here would smooth an already-smoothed value and the dot would
    // swim behind the pointer instead of trailing it.
    function frame() {
      var ex = mx - cx, ey = my - cy;
      if (Math.abs(ex) < 0.05 && Math.abs(ey) < 0.05) {
        cx = mx; cy = my; setX(cx); setY(cy);
        running = false;                 // caught up: stop burning frames
        return;
      }
      cx += ex * 0.15;
      cy += ey * 0.15;
      setX(cx); setY(cy);
      requestAnimationFrame(frame);
    }
    function kick() { if (!running) { running = true; requestAnimationFrame(frame); } }

    window.addEventListener('mousemove', function (e) {
      mx = e.clientX; my = e.clientY;
      if (!shown) {
        // First real move: .has-cursor hides the native pointer page-wide and fades
        // the dot in (the opacity is the sheet's).
        shown = true;
        cx = mx; cy = my;
        gsap.set(el, { x: mx, y: my });
        root.classList.add('has-cursor');
      }
      root.classList.remove('cursor-out');   // back inside the window
      kick();
    }, { passive: true });

    /* The dot is the pointer, so it answers the pointer leaving the window
       instead of stranding at the last edge; mouseenter and the next mousemove
       clear it. */
    root.addEventListener('mouseleave', function () { root.classList.add('cursor-out'); });
    root.addEventListener('mouseenter', function () { root.classList.remove('cursor-out'); });

    /* The one signal is colour: .cursor-active plus the two ink variants. Over
       a control inside #specimen the dot takes amber, elsewhere the target ink.
       The sheet owns every visual; this only names the state. */
    var HOT = 'a, button, label, summary, [data-magnetic]';
    // The footer grounds in the other pair, so the dot flips its ink there
    // (.on-foot).
    document.addEventListener('mouseover', function (e) {
      el.classList.toggle('on-foot', !!(e.target.closest && e.target.closest('.foot')));
    });
    document.addEventListener('mouseover', function (e) {
      var hot = e.target.closest && e.target.closest(HOT);
      // Both ways: the level test swaps a question out from under the pointer,
      // and a removed button never sends its mouseout.
      root.classList.toggle('cursor-active', !!hot);
      if (!hot) return;
      el.classList.toggle('is-specimen', !!hot.closest('#specimen'));
      el.classList.toggle('is-target', !!hot.closest('.contact__cta'));
      // the four pages' contact headline is a bubble; a note's is text
      el.classList.toggle('on-message', !!hot.closest('.sec--contact:not(.sec--contact-note) .contact__cta'));
      el.classList.toggle('on-offer', !!hot.closest('.page-cta--msg'));
    });
    document.addEventListener('mouseout', function (e) {
      if (e.target.closest && e.target.closest(HOT)) {
        root.classList.remove('cursor-active');
        el.classList.remove('is-specimen', 'is-target', 'on-message', 'on-offer');
      }
    });
  }

  /* ---------- pointer: magnetic pull on controls ----------
     Non-text controls only (.tool, the home mark), never running
     copy or text links. A 60px halo, up to 12px of displacement, peaking
     halfway out and back to zero at the rim. Past the reduced-motion return.
     The home mark is also a .reveal, so on first hover it drops `transform`
     from its transition list and quickTo owns the channel from then on. */
  /* ---------- in their words: the original behind a translation ----------
     A review translated for this page (data-original names the language it was
     written in) gets a switch in place of its mark. The row's second copy
     carries it too, since half the time it is the one on
     screen, so a press turns the review in both. Wired before the
     reduced-motion return: it is a control, not motion. */
  function initOriginals() {
    if (root.getAttribute('data-only') === 'en') return;
    var cards = [];
    document.querySelectorAll('.voice__q [data-original="en"]').forEach(function (p) {
      var card = p.closest('.voice, .said__quote'), mark = card.querySelector('.voice__tr');
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'voice__flip';
      [mark.textContent, 'Оригинал'].forEach(function (words) {
        b.appendChild(document.createElement('span')).textContent = words;
      });
      mark.textContent = '';
      mark.appendChild(b);
      card.classList.add('has-original');
      turn(card, false);
      cards.push(card);
    });
    if (!cards.length) return;
    // The two words never change, only which one is underlined; a screen
    // reader hears what is showing and what a press does.
    function turn(card, on) {
      card.classList.toggle('is-original', on);
      card.querySelector('.voice__flip').setAttribute('aria-label', on
        ? 'Оригинал. Показать перевод с английского'
        : 'Перевод с английского. Показать оригинал');
    }
    // On the row itself, not on the document: the marquee's own click listener
    // looks at the result, so this one has to have run by then.
    document.querySelectorAll('.voices__band, .said__quote').forEach(function (home) {
      home.addEventListener('click', function (e) {
        var b = e.target.closest('.voice__flip');
        if (!b) return;
        var card = b.closest('.voice, .said__quote');
        var on = !card.classList.contains('is-original');
        if (card === home) { turn(card, on); return; }   // the one under the opening stands alone
        var i = Array.prototype.indexOf.call(card.parentNode.children, card);
        home.querySelectorAll('.voices__list').forEach(function (l) { turn(l.children[i], on); });
      });
    });
    document.addEventListener('vitnyr:langchange', function () {
      document.querySelectorAll('.is-original').forEach(function (c) { turn(c, false); });
    });
  }

  /* ---------- in their words: the testimonials marquee ----------
     Past the reduced-motion return, so reduced motion keeps the static grid.
     The list is cloned once (aria-hidden, its buttons out of the tab order, so
     screen readers and the keyboard meet each quote once) and the track drifts one list-width, then
     wraps. The page's scroll steers it: down pushes it left and faster, up
     swings it right, then it eases back to a slow drift. Velocity comes from
     scrollPos() deltas, so native touch scrolling steers it too. Hover holds
     it, Pause stops it, and it idles while off screen.
     The reader can also take the row: a sideways trackpad swipe, a drag with
     the mouse or a finger, or the two arrows. It then rests before drifting on,
     the way it was last sent. Everything moves the same `x`, so the loop has no
     end in either direction. */
  function initVoices() {
    var band = document.querySelector('.voices__band');
    var track = band && band.querySelector('.voices__track');
    var list = track && track.querySelector('.voices__list');
    if (!list) return;
    var toggle = document.querySelector('.voices__toggle');
    var hint = document.querySelector('.voices__hint');

    var clone = list.cloneNode(true);
    clone.classList.add('is-clone');
    clone.setAttribute('aria-hidden', 'true');
    clone.querySelectorAll('button').forEach(function (b) { b.tabIndex = -1; });
    // a press in the copy works but leaves the focus where it was
    clone.addEventListener('mousedown', function (e) { if (e.target.closest('button')) e.preventDefault(); });
    track.appendChild(clone);
    band.classList.add('is-marquee');
    if (toggle) toggle.hidden = false;
    if (hint) hint.hidden = false;
    var steps = document.querySelector('.voices__steps');
    if (steps) steps.hidden = false;

    var REST = 6000;        // ms of quiet after the reader has moved the row
    var BASE = 38;          // px per second at rest
    var loopW = 0, x = 0, dir = -1, speed = 1;
    var held = false, paused = false, visible = false;
    var reading = false;              // an original is open: the row waits for its reader
    var lastY = scrollPos();
    var restUntil = 0, glide = 0;     // glide: px per second left from a throw
    var grab = null;                  // the pointer holding the row
    var step = null, stepAt = 0, stepTo = 0;   // an arrow's tween: now, and where it lands

    function wrap(v) { v = v % loopW; return v > 0 ? v - loopW : v; }
    // The reader moves the row: whatever else was moving it stops.
    function take() {
      if (step) { step.kill(); step = null; }
      glide = 0;
      restUntil = performance.now() + REST;
    }
    function push(px) {
      x += px;
      if (px) dir = px < 0 ? -1 : 1;
    }

    function measure() {
      loopW = clone.offsetLeft - list.offsetLeft;
      if (loopW > 0) x = x % loopW;
    }

    // On the ticker only while the row is near the screen (`visible`, below).
    function drift(time, dtMs) {
      var y = scrollPos();
      var dy = y - lastY;
      lastY = y;
      if (!loopW) return;
      var dt = Math.min(dtMs || 16, 64) / 1000;
      var v = dy / (dt * 60);                         // px per 60fps frame
      if (Math.abs(v) > 0.6) dir = v > 0 ? -1 : 1;
      var taken = !!(grab || step || glide) || performance.now() < restUntil;
      var want = (held || paused || reading || taken) ? 0 : 1 + Math.min(Math.abs(v) * 0.45, 9);
      speed += (want - speed) * Math.min(1, dt * (want > speed ? 6 : 2.5));
      if (!taken) x += dir * BASE * speed * dt;
      if (glide) {
        x += glide * dt;
        glide *= Math.exp(-3.2 * dt);
        if (Math.abs(glide) < 8) glide = 0;
      }
      x = wrap(x);
      // Only while the scroll is pushing it: the row leans into its own
      // direction of travel, then straightens as it settles to the drift.
      var skew = -dir * Math.min(Math.max(speed - 1, 0) * 0.8, 6);
      track.style.transform = 'translate3d(' + x.toFixed(2) + 'px,0,0) skewX(' + skew.toFixed(2) + 'deg)';
    }
    function near(on) {
      if (on === visible) return;
      visible = on;
      lastY = scrollPos();                 // the scroll that happened meanwhile is no push
      if (on) gsap.ticker.add(drift); else gsap.ticker.remove(drift);
    }

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        near(entries[entries.length - 1].isIntersecting);
      }, { rootMargin: '120px 0px' }).observe(band);
    } else near(true);

    if (finePointer) {
      band.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') held = true; });
      band.addEventListener('pointerleave', function () { held = false; });
    }

    /* Trackpad (and shift + wheel). A swipe keeps the axis it began on, so a
       slightly slanted one never moves the page and the row together; only a
       clear turn changes it. A sideways one is ours whole: preventDefault
       keeps the browser from going Back, stopPropagation keeps Lenis out. */
    var axis = '', wheelAt = 0;
    band.addEventListener('wheel', function (e) {
      if (e.ctrlKey || !loopW) return;                  // a pinch
      var ax = Math.abs(e.deltaX), ay = Math.abs(e.deltaY);
      var now = performance.now();
      if (now - wheelAt > 150) axis = '';
      wheelAt = now;
      if (!axis) axis = ax > ay ? 'x' : 'y';
      else if (axis === 'y' && ax > 4 && ax > ay * 2) axis = 'x';
      else if (axis === 'x' && ay > 4 && ay > ax * 2) axis = 'y';
      if (axis !== 'x') return;
      e.preventDefault();
      e.stopPropagation();
      take();
      push(-e.deltaX * (e.deltaMode === 1 ? 16 : 1));
    }, { passive: false });

    /* Drag, mouse or finger. The row is taken only after 5px sideways: until
       then a finger may be starting to scroll the page, which the browser
       takes over itself (touch-action: pan-y) and reports as pointercancel. */
    band.addEventListener('pointerdown', function (e) {
      if (!e.isPrimary || e.button !== 0 || !loopW) return;
      if (step || glide) take();                        // a touch catches it
      grab = { id: e.pointerId, from: e.clientX, at: e.clientX, live: false, path: [] };
    });
    window.addEventListener('pointermove', function (e) {
      if (!grab || e.pointerId !== grab.id) return;
      if (!e.buttons) { release(e); return; }           // let go outside the window
      if (!grab.live) {
        if (Math.abs(e.clientX - grab.from) < 5) return;
        grab.live = true;
        band.setPointerCapture(e.pointerId);
        band.classList.add('is-dragging');
      }
      take();
      push(e.clientX - grab.at);
      grab.at = e.clientX;
      grab.path.push([performance.now(), e.clientX]);
      if (grab.path.length > 12) grab.path.shift();
    }, { passive: true });
    function release(e) {
      if (!grab || e.pointerId !== grab.id) return;
      var g = grab, now = performance.now();
      grab = null;
      if (!g.live) return;
      band.classList.remove('is-dragging');
      take();
      if (e.type === 'pointercancel') return;
      // The throw: the pace of the last 100ms, none if the hand had stopped.
      var recent = g.path.filter(function (p) { return now - p[0] < 100; });
      if (recent.length < 2) return;
      var a = recent[0], b = recent[recent.length - 1];
      if (b[0] > a[0]) glide = Math.max(-2600, Math.min(2600, (b[1] - a[1]) / (b[0] - a[0]) * 1000));
    }
    window.addEventListener('pointerup', release);
    window.addEventListener('pointercancel', release);

    band.addEventListener('click', function (e) {
      if (!e.target.closest('.voice__flip')) return;
      take();
      reading = !!list.querySelector('.is-original');
    });
    document.addEventListener('vitnyr:langchange', function () { reading = false; });
    /* The keyboard on a review's button: the row brings that review on screen
       and stays. The browser would scroll the band to it instead, which leaves
       the row off its loop, so that scroll is undone. */
    band.addEventListener('scroll', function () { band.scrollLeft = 0; });
    band.addEventListener('focusin', function (e) {
      if (!e.target.matches(':focus-visible')) return;
      var card = e.target.closest('.voice'), first = firstCard();
      take();
      held = true;
      band.scrollLeft = 0;
      x = Math.min(0, edgeFor(first) - card.offsetLeft + first.offsetLeft);
    });
    band.addEventListener('focusout', function () { held = false; });

    function firstCard() {
      return Array.prototype.find.call(list.children, function (c) { return c.offsetWidth; });
    }
    // where a card starts when its words stand on the page's left edge
    function edgeFor(card) {
      return band.nextElementSibling.getBoundingClientRect().left - band.getBoundingClientRect().left
        - parseFloat(getComputedStyle(card).paddingLeft);
    }

    /* The arrows: the next review lands with its words on the page's own left
       edge. One that is nearly there already is passed over, so a press always
       moves; quick presses count on from where the last one lands. */
    function stepBy(way) {
      if (!loopW) return;
      // stepAt and stepTo run on past the loop's end, where x has wrapped
      var at = step ? stepAt : x, from = step ? stepTo : x;
      take();
      var cards = Array.prototype.filter.call(list.children, function (c) { return c.offsetWidth; });
      var edge = edgeFor(cards[0]);
      var least = cards[0].offsetWidth * 0.3;
      var move = Infinity;
      cards.forEach(function (c) {
        // how far the row travels this way to bring the card to the edge
        var d = (way * (from - edge + c.offsetLeft - cards[0].offsetLeft)) % loopW;
        if (d < 0) d += loopW;
        if (d < least) d += loopW;
        move = Math.min(move, d);
      });
      stepTo = from - way * move;
      dir = -way;
      stepAt = at;
      var p = { x: at };
      step = gsap.to(p, {
        x: stepTo, duration: D.hero, ease: EASE,
        onUpdate: function () { x = stepAt = p.x; },
        onComplete: function () { step = null; x = stepTo; restUntil = performance.now() + REST; }
      });
    }
    if (steps) {
      steps.addEventListener('click', function (e) {
        var b = e.target.closest('.voices__step');
        if (b) stepBy(Number(b.getAttribute('data-step')));
      });
      // Pointer or keyboard on the arrows: the reader is still reading.
      steps.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') held = true; });
      steps.addEventListener('pointerleave', function () { held = false; });
      steps.addEventListener('focusin', function (e) { if (e.target.matches(':focus-visible')) held = true; });
      steps.addEventListener('focusout', function () { held = false; });
    }

    if (toggle) {
      var pauseLbl = toggle.querySelector('.voices__toggle-pause');
      var playLbl = toggle.querySelector('.voices__toggle-play');
      toggle.addEventListener('click', function () {
        paused = !paused;
        toggle.setAttribute('aria-pressed', paused ? 'true' : 'false');
        pauseLbl.hidden = paused;
        playLbl.hidden = !paused;
      });
    }

    measure();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
    window.addEventListener('resize', measure, { passive: true });
    document.addEventListener('vitnyr:langchange', function () { requestAnimationFrame(measure); });
  }

  function initMagnetic() {
    if (!finePointer) return;
    var RADIUS = 60, PULL = 12;
    document.querySelectorAll('.tool, .origin__mark, .tools__hint').forEach(function (el) {
      var qx = gsap.quickTo(el, 'x', { duration: D.state, ease: EASE });
      var qy = gsap.quickTo(el, 'y', { duration: D.state, ease: EASE });
      var box = null;
      var freed = false;

      /* Measured once on enter, with the element's own translate subtracted,
         so the reading can't feed the displacement back into itself — and no
         layout is forced on every mousemove. */
      function capture() {
        /* A .reveal target still lists `transform` in its transition (for the
           rise). By the first hover that rise is long done; hand the channel
           to the pull so quickTo isn't fighting a 0.9s CSS ease. */
        if (!freed && el.classList.contains('reveal')) {
          el.style.transitionProperty = 'opacity';
          freed = true;
        }
        var r = el.getBoundingClientRect();
        var tx = Number(gsap.getProperty(el, 'x')) || 0;
        var ty = Number(gsap.getProperty(el, 'y')) || 0;
        box = {
          cx: r.left + r.width / 2 - tx,
          cy: r.top + r.height / 2 - ty,
          rx: r.width / 2 + RADIUS,
          ry: r.height / 2 + RADIUS
        };
      }

      el.addEventListener('mouseenter', capture);
      el.addEventListener('mousemove', function (e) {
        if (!box) capture();
        /* Normalised per axis against the element's own half-size, so a wide
           switch answers the pointer the same way a 19px icon button does
           instead of pinning at full pull across almost all of itself. */
        var nx = (e.clientX - box.cx) / box.rx;
        var ny = (e.clientY - box.cy) / box.ry;
        var d = Math.hypot(nx, ny);
        /* The vector is scaled, not each axis clamped, so PULL is a real
           ceiling on the distance moved — a diagonal can't reach PULL√2.
           Peaks at PULL halfway out and returns to zero at the edge, which
           keeps it continuous where the field ends. */
        var k = 4 * Math.max(0, 1 - d) * PULL;
        qx(nx * k); qy(ny * k);
      });
      el.addEventListener('mouseleave', function () {
        box = null;
        qx(0); qy(0);   // the same tween, retargeted — not a second one fighting it
      });
    });
  }

  /* ---------- a note's figures, full screen ----------
     The long-form notes' engravings open full screen on a click
     (or the corner button, for the keyboard): a native modal <dialog>, so
     Escape, the focus trap and the top layer come from the browser. The
     engravings are cloned as vectors, so the notes on them are sharp at
     screen size; both languages come along and the page's [data-l] rule shows one. Focus returns to the
     figure's button on close. Not motion: works under reduced motion. */
  function initFigureZoom() {
    var figs = document.querySelectorAll('.essay .essay__vig');
    if (!figs.length || typeof HTMLDialogElement !== 'function') return;
    var ICON_OPEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M10 20H4v-6M20 4l-6.5 6.5M4 20l6.5-6.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    var ICON_CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>';

    var box = document.createElement('dialog');
    box.className = 'figzoom';
    box.setAttribute('aria-labelledby', 'figzoom-cap');
    var close = document.createElement('button');
    close.type = 'button';
    close.className = 'figzoom__close';
    close.innerHTML = ICON_CLOSE;
    close.appendChild(hiddenWords('Close', 'Закрыть'));
    var media = document.createElement('div');
    var cap = document.createElement('p');
    cap.className = 'figzoom__cap';
    cap.id = 'figzoom-cap';
    box.appendChild(close);
    box.appendChild(media);
    box.appendChild(cap);
    document.body.appendChild(box);

    var opener = null;
    function open(fig, btn) {
      opener = btn;
      media.innerHTML = '';
      media.className = 'figzoom__media vig';
      media.appendChild(fig.querySelector('svg.vig__svg').cloneNode(true));
      var fc = fig.querySelector('figcaption');
      cap.innerHTML = fc ? fc.innerHTML : '';
      root.classList.add('figzoom-open');
      if (lenis) lenis.stop();
      box.showModal();
      media.scrollLeft = 0;
    }
    box.addEventListener('close', function () {
      if (box.open) return;   // reopened before this event landed
      root.classList.remove('figzoom-open');
      if (lenis) lenis.start();
      media.innerHTML = '';
      if (opener) opener.focus({ preventScroll: true });
    });
    // Any click closes it: on the figure, the margin or the button.
    box.addEventListener('click', function () { box.close(); });

    figs.forEach(function (fig) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'figzoom__open';
      btn.innerHTML = ICON_OPEN;
      btn.appendChild(hiddenWords('Open the figure full screen', 'Открыть рисунок на весь экран'));
      fig.appendChild(btn);
      fig.classList.add('is-zoomable');
      btn.addEventListener('click', function (e) { e.stopPropagation(); open(fig, btn); });
      fig.addEventListener('click', function (e) {
        if (e.target.closest('figcaption a')) return;
        open(fig, btn);
      });
    });
  }

  /* ---------- specimen permalinks ----------
     Each specimen has a stable id, so a reader can be sent to the one mistake
     that is theirs; a link to one opens its row. */
  function initSpecimenPermalinks() {
    /* A cold load of a specimen permalink lands on the specimen and moves focus
       into it; scroll alone is not navigation. Measured from offsetTop, since
       the .reveal's box still carries part of its rise. The jump runs twice
       because the masthead is shorter at rest than once scrolled, and it waits
       for load, after the browser's own jump to the fragment. */
    var landed = document.getElementById((location.hash || '').slice(1));
    if (landed && landed.classList.contains('spec') && !document.querySelector('.origin__mark')) {
      if (landed.tagName === 'DETAILS') landed.open = true;
      if (!landed.hasAttribute('tabindex')) landed.setAttribute('tabindex', '-1');
      landed.focus({ preventScroll: true });
      var land = function () {
        if (!lenis) return;   // reduced motion / no Lenis: the native jump and scroll-margin-top already land it
        navLock = true;       // a downward jump: keep the phone masthead from sliding away
        showMast();
        for (var pass = 0; pass < 2; pass++) {
          var y = 0;
          for (var n = landed; n; n = n.offsetParent) y += n.offsetTop;
          lenis.scrollTo(y - headerHeight(), { immediate: true, force: true });
        }
        requestAnimationFrame(releaseNav);
      };
      if (document.readyState === 'complete') land();
      else window.addEventListener('load', function () { requestAnimationFrame(land); });
    }
  }

  /* ---------- collage: a hash-routed full-screen view ----------
     #collage behaves like its own page. location.hash is the single source of
     truth, so Back and Forward work: Back drops the hash, hashchange fires,
     the view closes. Opening makes #app inert, moves focus to the heading and
     parks the Lenis scroll. The masthead stays on screen and in reach, as on
     every page (2026-12-15: the view had a shorter bar of its own, whose three
     icons scrolled to the photo groups while the same icons everywhere else
     open the discipline pages). With this file absent the view is the last
     section of the document. */
  function initCollageView() {
    var view = document.getElementById('collage');
    if (!view) return;
    var title = document.getElementById('collage-title');
    var homeLink = view.querySelector('[data-view-home]');       // "Igor Shatsev /" above the title
    var lockup = document.querySelector('.masthead .lockup');
    var contactLink = document.querySelector('.masthead .tools__hint');
    var mastLink = document.querySelector('.masthead .tools__photos');
    // The door (the "See me at work" band) is the one opener that morphs into
    // the view. The "Photos" links carry data-collage-link and open with the
    // plain crossfade, wired below.
    var opener = document.querySelector('[data-collage-open]');
    // "Photographs" in the line above the view's title is the door's morph target.
    var doorLabel = view.querySelector('.view__here');
    var canInert = 'inert' in HTMLElement.prototype;
    // everything the view covers, made inert while it is open
    var behind = [
      document.getElementById('app'),
      document.querySelector('.skip')
    ].filter(Boolean);
    function setBehindInert(on) { if (canInert) behind.forEach(function (el) { el.inert = on; }); }
    var returnFocus = null;
    var savedScroll = 0;   // where the site was when the view opened
    var leaveFor = null;   // an element to land on instead, when a masthead link closes the view
    var cameFromHome = false;   // opened from this page, so Back returns to it
    var applied = false;   // have the open side-effects run? The <head> script can set .collage-open on
                           // a deep link, so the class alone isn't the test.

    function bgScroll() { return lenis ? lenis.scroll : (window.scrollY || 0); }
    function bgScrollTo(y) {
      if (lenis) lenis.scrollTo(y, { immediate: true });
      else window.scrollTo(0, y);
    }

    // A warm open's click also puts #collage in the URL, and the browser's
    // scroll-to-fragment for it still runs on a later task. The open runs inside
    // a View Transition, so the scroll and focus snapshot is taken here,
    // synchronously, before withTransition() defers the rest.
    var openCaptured = false;
    function captureOpenState(cold) {
      returnFocus = (document.activeElement && document.activeElement !== document.body)
        ? document.activeElement : opener;
      savedScroll = cold ? 0 : bgScroll();
      openCaptured = true;
    }

    function applyOpen(cold) {
      if (applied) return;
      applied = true;
      if (!openCaptured) {
        // A deep link makes the browser scroll the document toward the
        // #collage element (last in the DOM); a cold open therefore returns
        // to the top, a warm one returns exactly where the reader was.
        returnFocus = (document.activeElement && document.activeElement !== document.body)
          ? document.activeElement : opener;
        savedScroll = cold ? 0 : bgScroll();
      }
      openCaptured = false;
      cameFromHome = !cold;
      root.classList.add('collage-open');        // CSS flips the view visible synchronously
      setBehindInert(true);
      if (mastLink) mastLink.setAttribute('aria-current', 'page');
      if (lenis) lenis.stop();
      view.scrollTop = 0;
      fitMasthead();
      followScroller(view);
      promoteCollageImages(view);   // first open: let the figures fetch
      armCollageReveals(view);   // first open: hand the tiles to their own observer
      initCollageLightbox(view);   // first open: wrap the tiles in real controls
      // Synchronous: rAF can be suspended in a background tab, and a deferred
      // focus move might never happen.
      if (title) title.focus({ preventScroll: true });
      /* On a deep link the browser's own scroll-to-fragment runs after this and
         focuses #collage (an overflow: auto container is focusable), undoing the
         line above. Re-assert the heading once the document settles, and reset
         the saved scroll so the way back returns to the top. */
      if (cold) {
        var settle = function () {
          if (!applied) return;
          savedScroll = 0;
          if (title && document.activeElement !== title) title.focus({ preventScroll: true });
        };
        if (document.readyState === 'complete') requestAnimationFrame(settle);
        else window.addEventListener('load', function reassert() {
          window.removeEventListener('load', reassert);
          settle();
        });
        // The fragment focus can also land after that settle (a race seen in
        // tests): whenever the view itself takes focus in the first seconds,
        // hand it straight back to the heading.
        var onViewFocus = function (e) { if (e.target === view) settle(); };
        view.addEventListener('focus', onViewFocus);
        setTimeout(function () { view.removeEventListener('focus', onViewFocus); }, 3000);
      }
    }

    function applyClose() {
      if (!applied) return;
      applied = false;
      closeLightbox();   // browser Back with a photo enlarged leaves both
      root.classList.remove('collage-open');
      setBehindInert(false);
      if (mastLink) mastLink.removeAttribute('aria-current');
      if (lenis) lenis.start();
      // Measured now, with the page laid out at its own width again.
      if (leaveFor) savedScroll = Math.max(0, leaveFor.getBoundingClientRect().top + bgScroll() - headerHeight());
      leaveFor = null;
      bgScrollTo(savedScroll);
      followScroller(null);
      if (returnFocus && returnFocus.focus) returnFocus.focus({ preventScroll: true });
      // Reopening lands on a settled view: every tile back to .is-in. Any the
      // observer hasn't fired stay observed.
      view.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('is-in'); });
    }

    /* The masthead is fixed to the window and the view has a scrollbar of its
       own; where scrollbars take room, the bar stops short of it. */
    function fitMasthead() {
      root.style.setProperty('--view-sb', (view.offsetWidth - view.clientWidth) + 'px');
    }
    window.addEventListener('resize', function () { if (applied) fitMasthead(); }, { passive: true });
    view.addEventListener('scroll', function () { if (scroller === view) onScroll(view.scrollTop); }, { passive: true });
    // The wheel over the bar's controls scrolls the photos, as it scrolls any page.
    if (mastEl) mastEl.addEventListener('wheel', function (e) {
      if (scroller === view && !e.ctrlKey) view.scrollBy(0, e.deltaY * (e.deltaMode === 1 ? 16 : 1));
    }, { passive: true });

    function sync(cold) { (location.hash === '#collage') ? applyOpen(cold) : applyClose(); }

    /* Both directions animate with a View Transition. applyOpen()'s class flip
       and focus move stay adjacent and synchronous inside whichever call runs
       them; withTransition()'s failsafe covers the callback never running. */
    function canTransition() {
      return typeof document.startViewTransition === 'function' && !reduce
        && document.visibilityState === 'visible';
    }
    // Shared by every route that transitions. `mutate` is one of sync()'s two
    // idempotent halves, so racing a direct call after a short failsafe costs
    // nothing if the update callback is merely slow.
    // html.vt-route switches the view's own opacity fade off while the
    // transition runs: the transition already fades the screen, and a second
    // fade inside it left the view half-transparent, the page's text showing
    // through it, for most of the open.
    function withTransition(mutate) {
      if (!canTransition()) { mutate(); return null; }
      root.classList.add('vt-route');
      var t = document.startViewTransition(mutate);
      var unroute = function () { root.classList.remove('vt-route'); };
      t.finished.then(unroute, unroute);
      var settled = false;
      var mark = function () { settled = true; };
      t.updateCallbackDone.then(mark, mark);
      setTimeout(function () { if (!settled) mutate(); }, 100);
      return t;
    }
    function routeAfterHashChange() {
      // Only a real open/closed flip takes the transition; otherwise every
      // unrelated in-page hash would fire an invisible crossfade.
      var opening = !applied && location.hash === '#collage';
      var closing = applied && location.hash !== '#collage';
      if (opening) captureOpenState(false);   // before the transition's own delay, see applyOpen
      if (opening || closing) withTransition(function () { sync(false); });
      else sync(false);
    }

    /* The door: "See me at work" morphs into the view's "Photographs" label, so
       the way in reads as one element moving. Both ends carry the same
       view-transition-name for one transition only (the source before the call,
       the destination inside the callback), cleared once it settles. */
    var DOOR_NAME = 'collage-door';
    function openWithDoorMorph() {
      if (!canTransition() || !opener || !doorLabel) { sync(false); return; }
      captureOpenState(false);   // before the transition's own delay, see applyOpen
      opener.style.viewTransitionName = DOOR_NAME;
      var t = withTransition(function () {
        sync(false);
        opener.style.viewTransitionName = '';
        doorLabel.style.viewTransitionName = DOOR_NAME;
      });
      if (t) {
        var release = function () { doorLabel.style.viewTransitionName = ''; };
        t.finished.then(release, release);
      }
    }

    function leave() {
      // Real history keeps forward working; only synthesise a state if we'd
      // otherwise walk off the site (deep link opened in a fresh tab).
      if (window.history.length > 1) window.history.back();
      else {
        history.replaceState(null, '', location.pathname + location.search);
        routeAfterHashChange();
      }
    }

    if (opener) opener.addEventListener('click', function (e) {
      e.preventDefault();
      if (history.pushState) history.pushState(null, '', '#collage');
      else location.hash = 'collage';
      openWithDoorMorph();
    });
    document.querySelectorAll('[data-collage-link]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        if (location.hash === '#collage') {   // already here: to the top, like any current page's link
          view.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
          return;
        }
        if (history.pushState) history.pushState(null, '', '#collage');
        else location.hash = 'collage';
        routeAfterHashChange();
      });
    });

    // Start the photos downloading as soon as a reader reaches for the view
    // (hover, focus or touch on a way in), so they are there when it opens
    // rather than filling in during the first seconds.
    var warmPhotos = function () { promoteCollageImages(view); };
    document.querySelectorAll('[data-collage-link], [data-collage-open]').forEach(function (a) {
      ['pointerenter', 'focus', 'touchstart'].forEach(function (ev) {
        a.addEventListener(ev, warmPhotos, { once: true, passive: true });
      });
    });

    /* The contents line beside the count ("English 3, Chess 6, Climbing 6"):
       slide that group's label up under the masthead and focus its heading. Native smooth scroll on
       the view's own container (Lenis is parked), instant under reduced motion.
       Synchronous, not in a rAF, for the same reason as applyOpen's focus. */
    var jumpers = document.querySelectorAll('[data-collage-jump]');
    var JUMP_GAP = 16;   // breathing room left between the masthead and the landed label
    function jumpToGroup(key) {
      var heading = document.getElementById('collage-' + key);
      if (!heading) return;
      var group = heading.closest('.view__group');
      var anchor = (group && group.querySelector('.label')) || heading;
      navLock = true;   // the phone bar stays while the photos pass, so its height holds
      showMast();
      setTimeout(releaseNav, 900);
      var top = anchor.getBoundingClientRect().top
              - view.getBoundingClientRect().top
              + view.scrollTop - headerHeight() - JUMP_GAP;
      if (top < 0) top = 0;
      if (view.scrollTo) view.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
      else view.scrollTop = top;
      heading.focus({ preventScroll: true });   // preventScroll: don't fight the scroll
    }
    jumpers.forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        jumpToGroup(btn.getAttribute('data-collage-jump'));
      });
    });

    /* Out of the view by a link. The masthead's mark goes to the top of home
       and "message me" to its contact section; #app is covered, so the plain
       in-page jump can't run and the close lands there instead. pushState fires
       no hashchange, so the transition is called by hand. */
    function leaveTo(hash) {
      if (history.pushState) history.pushState(null, '', hash || (location.pathname + location.search));
      else location.hash = hash;
      savedScroll = 0;
      returnFocus = null;
      var target = hash && hash !== '#top' && document.querySelector(hash);
      if (target) {
        leaveFor = target;
        if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1');
        returnFocus = target;
      }
      withTransition(applyClose);
    }
    [lockup, contactLink].forEach(function (a) {
      if (a) a.addEventListener('click', function (e) {
        if (!applied) return;
        e.preventDefault();
        leaveTo(a.getAttribute('href'));
      });
    });
    // "Igor Shatsev /" is the way back: to the place on home the reader left,
    // or to the top of home if they arrived from another page.
    if (homeLink) homeLink.addEventListener('click', function (e) {
      if (!applied || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault();
      if (cameFromHome) leave();
      else leaveTo('');
    });
    window.addEventListener('hashchange', function () { routeAfterHashChange(); });
    document.addEventListener('keydown', function (e) {
      // The lightbox sits on top with its own Escape handler; this one waits, so
      // Escape closes one layer at a time.
      if ((e.key === 'Escape' || e.key === 'Esc') && applied && !lightboxOpen) {
        e.preventDefault(); leave();
      }
    });

    sync(true);   // deep-link path; the <head> script already set .collage-open
  }

  /* ---------- who: the rows answer the question ----------
     Each row gets an invisible overlay <button> (built here, so a no-JS
     reader sees plain rows and a static CTA) with a tick box at its right
     end. Any number can be ticked (it was one at a time until 2026-12-15, and
     nothing on the page said so); each adds a first-person clause from the
     row's data-prefill-* to the Telegram message, in the page's order. Interaction, not decoration: wired before the
     reduced-motion return. */
  function initWhoRows() {
    var cta = document.querySelector('.contact__cta');
    var rows = document.querySelectorAll('.rows > li');
    var ref = cta && cta.getAttribute('data-href-en');
    if (!cta || !rows.length || !ref || ref.indexOf('?text=') < 0) return;

    var BASE = ref.slice(0, ref.indexOf('?text=') + 6);   // "https://t.me/<handle>?text="
    var picked = [];                                       // ticked row indexes, in page order

    function lang() { return root.getAttribute('data-lang') === 'ru' ? 'ru' : 'en'; }
    function decodedBase(l) {
      var h = cta.getAttribute('data-href-' + l) || '';
      var i = h.indexOf('?text=');
      return i < 0 ? '' : decodeURIComponent(h.slice(i + 6));
    }
    // The one place the offer's Telegram links are written: the CTA, the phone
    // contact bar (.dock, or its .dock__msg half), the footer's "Your move" line and the draft preview.
    // No pick: theme.js's per-language default. Picks: the base message, " — ",
    // and each ticked row's clause (full sentences) in the current language.
    // .page-cta only where it already opens Telegram: the quiz's goes to the level test.
    var targets = document.querySelectorAll('.contact__cta, a.dock, .dock__msg, .foot__move, .page-cta[href*="t.me/"]');
    // "or by email" keeps its own address and subject, and gets the picks as the letter's text.
    // On a Russian discipline page it also stands under the hero's button: the same link.
    var mail = document.querySelector('.contact__mail a');
    var mails = document.querySelectorAll('.contact__mail a, .page-hero__mail a');
    var draft = document.querySelector('.contact__draft');
    // the phone bar counts the picks under its offer (style.css, [data-picked])
    var offer = document.querySelector('.dock__k, .dock__msg .dock__v > span');
    function updateCta() {
      var l = lang();
      var href = cta.getAttribute('data-href-' + l);
      var message = null;
      if (picked.length) {
        var clauses = picked.map(function (i) { return rows[i].getAttribute('data-prefill-' + l) || ''; });
        message = decodedBase(l) + ' — ' + clauses.join(' ');
        href = BASE + encodeURIComponent(message);
      }
      targets.forEach(function (a) { a.setAttribute('href', href); });
      var letter = mail && mail.getAttribute('data-href-' + l)
        + (message === null ? '' : '&body=' + encodeURIComponent(message));
      mails.forEach(function (a) { a.setAttribute('href', letter); });
      if (offer) {
        if (picked.length) offer.setAttribute('data-picked', (l === 'ru' ? 'В сообщении: ' : 'In your message: ') + picked.length);
        else offer.removeAttribute('data-picked');
      }
      if (!draft) return;
      if (message === null) {
        draft.classList.remove('is-in');
        draft.hidden = true;
        draft.textContent = '';
        return;
      }
      draft.textContent = l === 'ru' ? '«' + message + '»' : '“' + message + '”';
      if (draft.hidden) {
        draft.hidden = false;
        requestAnimationFrame(function () { draft.classList.add('is-in'); });
      }
    }

    // The pick status under the rows: silent at rest; while anything is ticked
    // it says so (with the count from two up) and points at the contact
    // section. aria-live, so a tick and an untick are both announced.
    var list = document.querySelector('.rows');
    var status = document.createElement('p');
    status.className = 'rows__status';
    status.setAttribute('aria-live', 'polite');
    list.parentNode.insertBefore(status, list.nextSibling);
    function twin(en, ru, cls) {
      var t = document.createElement('span');
      if (cls) t.className = cls;
      t.setAttribute('data-en', en);
      t.setAttribute('data-ru', ru);
      t.textContent = t.dataset[lang()];
      return t;
    }
    function setStatus(added) {
      var shown = !!status.querySelector('a');
      status.textContent = '';
      if (!added) status.appendChild(twin('Removed from your message. ', 'Убрано из сообщения. ', 'vh'));
      if (!picked.length) return;
      var a = document.createElement('a');
      a.href = '#contact';
      a.appendChild(picked.length === 1
        ? twin('Added to your message', 'Добавлено в ваше сообщение')
        : twin('Added to your message: ' + picked.length, 'Добавлено в ваше сообщение: ' + picked.length));
      a.insertAdjacentHTML('beforeend', '<svg viewBox="0 0 12 24" aria-hidden="true"><path d="M6 0 V22 M1 17 L6 22 L11 17" fill="none" stroke="currentColor" stroke-width="1.25"/></svg>');
      a.addEventListener('click', function (e) {
        var dest = document.getElementById('contact');
        if (!dest) return;
        e.preventDefault();
        jumpTo(dest);
      });
      status.appendChild(a);
      // it fades in once; a second tick only changes the count
      if (shown) a.classList.add('is-in');
      else requestAnimationFrame(function () { a.classList.add('is-in'); });
    }

    rows.forEach(function (li, i) {
      var h3 = li.querySelector('h3');
      if (!h3) return;
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'row__pick';
      btn.setAttribute('aria-pressed', 'false');
      /* Named by a visually hidden span carrying the heading's own data-en/data-ru,
         so applyLang() keeps it in the right language. applyLang has already run,
         so the first text is set here. */
      var vh = document.createElement('span');
      vh.className = 'vh';
      if (h3.dataset.en) vh.setAttribute('data-en', h3.dataset.en);
      if (h3.dataset.ru) vh.setAttribute('data-ru', h3.dataset.ru);
      vh.textContent = h3.dataset[lang()] || h3.textContent || '';
      btn.appendChild(vh);
      btn.insertAdjacentHTML('beforeend', '<svg class="row__box" viewBox="0 0 18 18" aria-hidden="true" fill="none"><rect x=".5" y=".5" width="17" height="17" stroke="currentColor"/><path class="row__tick" pathLength="1" d="M4 9.5 7.5 13 14 5"/></svg>');
      btn.addEventListener('click', function () {
        var on = picked.indexOf(i) < 0;
        picked = on ? picked.concat(i).sort(function (a, b) { return a - b; })
                    : picked.filter(function (j) { return j !== i; });
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        li.classList.toggle('is-picked', on);
        updateCta();
        setStatus(on);
      });
      li.appendChild(btn);
    });

    // A language switch resets the default href and fires this; the one writer
    // recomposes a live pick in the new language.
    document.addEventListener('vitnyr:langchange', updateCta);
    // initChain's For me / For my child switch rewrites the rows' clauses
    document.addEventListener('vitnyr:whochange', updateCta);
  }

  /* ---------- who, as a chain (English, chess, climbing) ----------
     A list marked data-chain becomes a ring of links seen from just above:
     one upright link per row, joined by links lying flat. The row at the
     front is the one on show; ticking it (initWhoRows owns the tick and the
     message) turns its link amber and breaks it. Drag, the arrows, the
     numbers or a click on a link turn the ring.
     Drawn on a canvas because every link has to interlock at every angle:
     each is cut into short pieces and painted back to front, and the shading
     is worked out against a light that stays put while the chain turns.
     A row marked .rows__kid (chess: a parent looking for a coach) is no
     link: it becomes a For me / For my child switch above the ring, ticked
     through its own pick button so its clause leads the message, and it
     swaps every row for the .row__kid twin inside it, clauses included.
     A control, so it is wired before the reduced-motion return: there it
     jumps instead of turning. */
  function initChain() {
    var list = document.querySelector('.rows[data-chain]');
    if (!list || !list.querySelector('.row__pick')) return;
    var kid = list.querySelector(':scope > .rows__kid');
    var rows = Array.prototype.slice.call(list.children).filter(function (li) { return li !== kid; });
    var n = rows.length, LINKS = n * 2, TAU = Math.PI * 2, PIECES = 72;
    function lang() { return root.getAttribute('data-lang') === 'ru' ? 'ru' : 'en'; }
    function words(en, ru, cls) {
      var s = document.createElement('span');
      if (cls) s.className = cls;
      s.setAttribute('data-en', en); s.setAttribute('data-ru', ru);
      s.textContent = lang() === 'ru' ? ru : en;
      return s;
    }
    function button(cls) {
      var b = document.createElement('button');
      b.type = 'button';
      if (cls) b.className = cls;
      return b;
    }

    /* ----- the parts ----- */
    var wrap = document.createElement('div'), ring = document.createElement('div');
    var stage = document.createElement('div'), dots = document.createElement('div');
    var canvas = document.createElement('canvas'), ctx = canvas.getContext('2d');
    if (!ctx) return;
    wrap.className = 'chain'; ring.className = 'chain__ring reveal';
    stage.className = 'chain__stage reveal'; dots.className = 'chain__dots';
    canvas.setAttribute('aria-hidden', 'true');
    ring.appendChild(canvas);
    list.parentNode.insertBefore(wrap, list);
    function arrow(step, en, ru, d) {
      var b = button('chain__nav');
      b.appendChild(words(en, ru, 'vh'));
      b.insertAdjacentHTML('beforeend', '<svg viewBox="0 0 26 12" aria-hidden="true"><path d="' + d + '" fill="none" stroke="currentColor" stroke-width="1.25"/></svg>');
      b.addEventListener('click', function () { turnTo(front + step); });
      return b;
    }
    stage.appendChild(arrow(-1, 'Previous link', 'Предыдущее звено', 'M26 6H2M7 1 2 6l5 5'));
    stage.appendChild(list);
    stage.appendChild(arrow(1, 'Next link', 'Следующее звено', 'M0 6h24M19 1l5 5-5 5'));
    rows.forEach(function (li, i) {
      li.classList.remove('reveal');           // the stage rises as one; the row's own opacity is the turn's
      var pick = li.querySelector('.row__pick');
      pick.appendChild(words('That’s me', 'Это про меня', 'chain__me'));
      if (kid) pick.appendChild(words('That’s my child', 'Это про ребёнка', 'chain__them'));
      var h3 = li.querySelector('h3'), b = button();
      b.appendChild(words(h3.dataset.en || h3.textContent, h3.dataset.ru || h3.textContent, 'vh'));
      b.insertAdjacentHTML('beforeend', '<span aria-hidden="true">' + (i + 1) + '</span>');
      b.addEventListener('click', function () { turnTo(i); });
      dots.appendChild(b);
    });
    if (kid) wrap.appendChild(forWhom());
    wrap.appendChild(ring); wrap.appendChild(stage); wrap.appendChild(dots);

    function forWhom() {
      var group = document.createElement('div'), kidPick = kid.querySelector('.row__pick');
      group.className = 'chain__for';
      group.setAttribute('role', 'group');
      group.appendChild(words('Who the lessons are for', 'Для кого занятия', 'vh'));
      [['For me', 'Для себя'], ['For my child', 'Для ребёнка']].forEach(function (w, i) {
        var b = button();
        b.setAttribute('aria-pressed', i ? 'false' : 'true');
        b.appendChild(words(w[0], w[1]));
        b.addEventListener('click', function () {
          var on = !!i;
          if (on === wrap.classList.contains('is-kid')) return;
          wrap.classList.toggle('is-kid', on);
          // the contact section's smaller first step and its terms have a parent's twin
          Array.prototype.forEach.call(document.querySelectorAll('.contact__text [data-for]'), function (p) { p.hidden = (p.getAttribute('data-for') === 'child') !== on; });
          Array.prototype.forEach.call(group.querySelectorAll('button'), function (x, j) { x.setAttribute('aria-pressed', (j === 1) === on ? 'true' : 'false'); });
          rows.forEach(function (li) {
            var twin = li.querySelector('.row__kid'), name = li.querySelector('.row__pick .vh');
            if (!twin) return;
            Array.prototype.forEach.call(li.children, function (el) { if (el.matches('h3, p')) el.hidden = on; });
            twin.hidden = !on;
            ['en', 'ru'].forEach(function (l) {
              if (!li.hasAttribute('data-self-prefill-' + l)) li.setAttribute('data-self-prefill-' + l, li.getAttribute('data-prefill-' + l));
              li.setAttribute('data-prefill-' + l, li.getAttribute((on ? 'data-kid-prefill-' : 'data-self-prefill-') + l));
            });
            var h3 = (on ? twin : li).querySelector('h3');
            name.setAttribute('data-en', h3.dataset.en); name.setAttribute('data-ru', h3.dataset.ru);
            name.textContent = h3.dataset[lang()];
          });
          Array.prototype.forEach.call(dots.children, function (d, j) {
            var h3 = (on ? rows[j].querySelector('.row__kid') : rows[j]).querySelector('h3'), name = d.querySelector('.vh');
            name.setAttribute('data-en', h3.dataset.en); name.setAttribute('data-ru', h3.dataset.ru);
            name.textContent = h3.dataset[lang()];
          });
          if (kidPick.getAttribute('aria-pressed') !== String(on)) kidPick.click();   // its clause, and the message, follow
          else document.dispatchEvent(new CustomEvent('vitnyr:whochange'));
        });
        group.appendChild(b);
      });
      return group;
    }

    /* ----- the ring's geometry: world radius 1, `size` px to the unit ----- */
    var chord = 2 * Math.sin(Math.PI / LINKS), tube = chord * 0.082, half = chord / 2 + tube, tall = chord * 0.29;
    var TILT = 0.17, EYE = 3.6, ct = Math.cos(TILT), st = Math.sin(TILT);
    var LIGHT = [-0.421, 0.803, 0.421];
    // one link's centre line, a stadium walked in even steps: [x, y, normal x, normal y]
    var path = (function () {
      var s = half - tall, arc = Math.PI * tall, L = 4 * s + 2 * arc, out = [];
      for (var i = 0; i < PIECES; i++) {
        var d = i / PIECES * L, t;
        if (d < s) out.push([d, tall, 0, 1]);
        else if ((d -= s) < arc) { t = d / tall; out.push([s + tall * Math.sin(t), tall * Math.cos(t), Math.sin(t), Math.cos(t)]); }
        else if ((d -= arc) < 2 * s) out.push([s - d, -tall, 0, -1]);
        else if ((d -= 2 * s) < arc) { t = d / tall; out.push([-s - tall * Math.sin(t), -tall * Math.cos(t), -Math.sin(t), -Math.cos(t)]); }
        else out.push([-s + d - arc, tall, 0, 1]);
      }
      return out;
    })();
    var W = 0, H = 0, size = 0, mid = 0;
    function cam(p) { return [p[0], p[1] * ct - p[2] * st, p[2] * ct + p[1] * st]; }
    function flat(p) { var k = EYE / (EYE - p[2]); return [W / 2 + p[0] * k * size, mid - p[1] * k * size]; }
    function mix(a, x, b, y) { return [a[0] * x + b[0] * y, a[1] * x + b[1] * y, a[2] * x + b[2] * y]; }
    function add(a, b) { return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]; }
    // a fixed scatter, so the hatching sits on its link instead of flickering
    function noise(i, j) { var x = Math.sin(i * 127.1 + j * 311.7) * 43758.5; return x - Math.floor(x); }

    var pos = 0, front = 0, broken = rows.map(function () { return 0; });
    function centre(i) { var a = (i - pos) * TAU / n; return flat(cam([Math.sin(a), 0, Math.cos(a)])); }

    function pieces() {
      var out = [];
      for (var k = 0; k < LINKS; k++) {
        var a = (k / 2 - pos) * TAU / n, s = Math.sin(a), c = Math.cos(a), up = k % 2 === 0;
        var O = cam([s, 0, c]), T = cam([c, 0, -s]);
        var Q = cam(up ? [0, 1, 0] : [s, 0, c]), B = cam(up ? [s, 0, c] : [0, -1, 0]);
        var w = up ? broken[k / 2] : 0, pts = [];
        for (var i = 0; i < PIECES; i++) {
          var x = path[i][0], y = path[i][1];
          if (w && y > 0) y -= w * tall * 0.17 * (1 - Math.min(1, Math.abs(x) / half));   // the broken bar sags
          var p = add(O, mix(T, x, Q, y)), N = mix(T, path[i][2], Q, path[i][3]);
          var m = Math.hypot(N[2], B[2]) || 1;
          var edge = mix(N, B[2] / m, B, -N[2] / m), face = mix(N, N[2] / m, B, B[2] / m);
          pts.push({ p: p, edge: edge, face: face, a: flat(add(p, mix(edge, tube, edge, 0))), z: flat(add(p, mix(edge, -tube, edge, 0))) });
        }
        for (i = 0; i < PIECES; i++) {
          if (w > 0.3 && (i < 2 || i > PIECES - 3)) continue;                             // the gap
          var q = pts[i], r = pts[(i + 1) % PIECES], dz = r.p[2] - q.p[2];
          var run = Math.hypot(r.p[0] - q.p[0], r.p[1] - q.p[1], dz) || 1;
          if (Math.abs(dz) / run > 0.72) {
            // seen end-on a tube has no sides: close it with a disc, its outline laid in behind
            var at = flat(q.p), rad = tube * size * EYE / (EYE - q.p[2]);
            out.push({ depth: q.p[2] - tube * 2.6, z: q.p[2], w: w, at: at, rad: rad, ink: true });
            out.push({ depth: q.p[2] - tube * 0.02, z: q.p[2], w: w, at: at, rad: rad });
          }
          var d = (q.p[2] + r.p[2]) / 2;
          out.push({ depth: d, z: d, w: w, k: k, i: i, q: q, r: r, tear: w > 0.3 ? (i === 2 ? q : i === PIECES - 3 ? r : null) : null });
        }
      }
      return out.sort(function (a, b) { return a.depth - b.depth; });
    }

    function draw() {
      if (!W) return;
      var css = getComputedStyle(root);
      var paper = css.getPropertyValue('--bg').trim(), ink = css.getPropertyValue('--fg').trim(), amber = css.getPropertyValue('--amber').trim();
      var i, t, dpr = Math.min(window.devicePixelRatio || 1, 2);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      ctx.lineCap = ctx.lineJoin = 'round';
      // the plates' sky: a few hairlines that stay still
      ctx.strokeStyle = ink; ctx.lineWidth = 0.6; ctx.globalAlpha = 0.24;
      ctx.beginPath();
      for (i = 0; i < Math.round(H * W / (W < 600 ? 2600 : 6600)); i++) {
        var sy = 10 + Math.round(noise(i, 1) * (H - 20) / 6) * 6, sx = W * (0.02 + noise(i, 2) * 0.9);
        ctx.moveTo(sx, sy); ctx.lineTo(Math.min(sx + 30 + noise(i, 3) * W * 0.13, W * 0.98), sy);
      }
      ctx.stroke();
      pieces().forEach(function (s) {
        var near = Math.max(0, Math.min(1, (s.z + 1) / 2)), alpha = 0.24 + 0.72 * near * near;
        var line = 0.8 + 0.9 * near, color = s.w > 0.02 ? amber : ink;
        if (s.w > 0.02) alpha = Math.max(alpha, 0.62);
        ctx.globalAlpha = 1;
        ctx.fillStyle = ctx.strokeStyle = paper;
        if (s.at) {
          ctx.beginPath(); ctx.arc(s.at[0], s.at[1], s.rad + (s.ink ? line / 2 : -line / 2), 0, TAU); ctx.fill();
          if (s.ink) { ctx.globalAlpha = alpha; ctx.fillStyle = color; ctx.fill(); }
          return;
        }
        var q = s.q, r = s.r;
        ctx.lineWidth = 0.8;
        ctx.beginPath(); ctx.moveTo(q.a[0], q.a[1]); ctx.lineTo(r.a[0], r.a[1]); ctx.lineTo(r.z[0], r.z[1]); ctx.lineTo(q.z[0], q.z[1]); ctx.closePath();
        ctx.fill(); ctx.stroke();
        ctx.strokeStyle = color; ctx.globalAlpha = alpha;
        // the hatching: arcs round the tube, on its dark side only
        var width = Math.hypot(q.a[0] - q.z[0], q.a[1] - q.z[1]) || 1;
        var step = Math.abs((r.a[0] - q.a[0]) * (q.z[1] - q.a[1]) - (r.a[1] - q.a[1]) * (q.z[0] - q.a[0])) / width;
        if (step > 0.9) {
          var limit = (s.i % 2 ? 0.02 : 0.42) + (noise(s.k, s.i) - 0.5) * 0.3, down = false;
          ctx.lineWidth = 0.6 + 0.45 * near;
          ctx.beginPath();
          for (t = 0; t <= 10; t++) {
            var v = mix(q.edge, Math.cos(Math.PI * t / 10), q.face, Math.sin(Math.PI * t / 10));
            if (v[0] * LIGHT[0] + v[1] * LIGHT[1] + v[2] * LIGHT[2] >= limit) { down = false; continue; }
            var pt = flat(add(q.p, mix(v, tube * 0.97, v, 0)));
            if (down) ctx.lineTo(pt[0], pt[1]); else ctx.moveTo(pt[0], pt[1]);
            down = true;
          }
          ctx.stroke();
        }
        ctx.lineWidth = line;
        ctx.beginPath(); ctx.moveTo(q.a[0], q.a[1]); ctx.lineTo(r.a[0], r.a[1]); ctx.moveTo(q.z[0], q.z[1]); ctx.lineTo(r.z[0], r.z[1]); ctx.stroke();
        if (s.tear) {
          var A = s.tear.a, Z = s.tear.z, ux = Z[0] - A[0], uy = Z[1] - A[1];
          ctx.beginPath(); ctx.moveTo(A[0], A[1]);
          [[0.3, 0.26], [0.55, -0.09], [0.78, 0.21]].forEach(function (z) { ctx.lineTo(A[0] + ux * z[0] + uy * z[1], A[1] + uy * z[0] - ux * z[1]); });
          ctx.lineTo(Z[0], Z[1]); ctx.stroke();
        }
      });
      ctx.globalAlpha = 1;
    }

    /* ----- turning and breaking ----- */
    var spin = null, queued = false;
    function redraw() {
      if (queued) return;
      queued = true;
      requestAnimationFrame(function () { queued = false; draw(); });
    }
    function show(i) {
      front = ((i % n) + n) % n;
      rows.forEach(function (li, j) { li.classList.toggle('is-front', j === front); });
      Array.prototype.forEach.call(dots.children, function (b, j) {
        b.classList.toggle('is-front', j === front);
        if (j === front) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
      });
    }
    function turnTo(i) {
      var to = i + n * Math.round((pos - i) / n), o = { v: pos };   // the short way round
      if (spin) spin.kill();
      show(i);
      if (reduce) { pos = to; redraw(); return; }
      spin = gsap.to(o, { v: to, duration: D.hero, ease: EASE, onUpdate: function () { pos = o.v; draw(); } });
    }
    list.addEventListener('click', function (e) {
      if (!e.target.closest('.row__pick') || e.target.closest('li') !== rows[front]) return;
      var i = front, on = rows[i].classList.contains('is-picked'), o = { v: broken[i] };
      dots.children[i].classList.toggle('is-picked', on);
      if (reduce) { broken[i] = on ? 1 : 0; redraw(); return; }
      gsap.to(o, { v: on ? 1 : 0, duration: D.micro, ease: EASE, onUpdate: function () { broken[i] = o.v; redraw(); } });
    });

    var grip = null;
    ring.addEventListener('pointerdown', function (e) {
      if (e.button) return;
      if (spin) spin.kill();
      grip = { x: e.clientX, pos: pos, moved: false };
      ring.setPointerCapture(e.pointerId);
    });
    ring.addEventListener('pointermove', function (e) {
      if (!grip) return;
      var dx = e.clientX - grip.x;
      if (Math.abs(dx) > 5) { grip.moved = true; ring.classList.add('is-dragging'); }
      if (!grip.moved) return;
      pos = grip.pos - dx / (size * 1.25 * TAU / n);
      if ((((Math.round(pos) % n) + n) % n) !== front) show(Math.round(pos));
      redraw();
    });
    function letGo(e) {
      if (!grip) return;
      var g = grip, went = pos - g.pos, i, best = -1, near = 80;
      grip = null;
      ring.classList.remove('is-dragging');
      if (g.moved || e.type === 'pointercancel') {
        // a short pull still moves on by one
        turnTo(g.moved && Math.abs(went) > 0.08 && Math.abs(went) < 0.5 ? front + (went > 0 ? 1 : -1) : front);
        return;
      }
      var box = ring.getBoundingClientRect();
      for (i = 0; i < n; i++) {
        var c = centre(i), d = Math.hypot(c[0] - e.clientX + box.left, c[1] - e.clientY + box.top);
        if (d < near) { near = d; best = i; }
      }
      if (best === front) rows[front].querySelector('.row__pick').click();
      else turnTo(best < 0 ? front : best);
    }
    ring.addEventListener('pointerup', letGo);
    ring.addEventListener('pointercancel', letGo);

    function measure() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = ring.clientWidth; H = ring.clientHeight;
      canvas.width = W * dpr; canvas.height = H * dpr;
      size = W < 600 ? 212 : Math.min(W * 0.25, 312);
      var f = EYE / (EYE - ct), b = EYE / (EYE + ct);          // centred between the far link's top and the front one's foot
      mid = H / 2 + (b * (st + tall) - f * (st + tall)) * size / 2;
      draw();
    }
    show(0);
    measure();
    window.addEventListener('resize', measure);
    new MutationObserver(redraw).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  }

  /* ---------- phone contact bar ----------
     Shows .dock whenever the hero's own CTA (.page-cta) is off screen, so a
     phone always has a way to act, from the first screen on. Hidden while #contact or the
     footer is on screen, so it never doubles a real CTA. Visibility, not
     motion: wired before the reduced-motion return. */
  function initDock() {
    var dock = document.querySelector('.dock');
    var hero = document.getElementById('hero');
    var contact = document.getElementById('contact');
    // The footer is pinned under <main> (the curtain), so it's geometrically
    // on screen the whole time; its flow edge is what says it's uncovered.
    var foot = document.querySelector('.foot-edge');
    if (!dock || !hero || !contact || !('IntersectionObserver' in window)) return;
    var cta = hero.querySelector('.page-cta');
    var state = { ctaOut: !cta, contact: false, foot: false };
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.target === cta) state.ctaOut = !en.isIntersecting;
        else if (en.target === contact) state.contact = en.isIntersecting;
        else state.foot = en.isIntersecting || en.boundingClientRect.top < 0;
      });
      var on = state.ctaOut && !state.contact && !state.foot;
      dock.classList.toggle('is-on', on);
    }, { rootMargin: '0px 0px -56px 0px' });
    if (cta) io.observe(cta);
    io.observe(contact); if (foot) io.observe(foot);
  }

  /* ---------- after a tap on a Telegram link ----------
     The link opens the app or a new tab, and this page never learns what came
     of it. From Russia t.me is mostly blocked or broken (about four in five of
     OONI's tests, September to December 2026), and some readers have no Telegram.
     So whoever comes back is told when Igor replies and given two ways round:
     the app itself, past the t.me page, with the same message, and email.
     The tap is kept in the tab: a browser inside an app (LinkedIn's) may open
     the link in place of this page, and Back can then load it afresh. */
  function initSent() {
    var KEY = 'vitnyr-sent', tapped = '', from = null;
    function keep(href) {
      tapped = href;
      try { if (href) sessionStorage.setItem(KEY, href); else sessionStorage.removeItem(KEY); } catch (e) {}
    }
    try { tapped = sessionStorage.getItem(KEY) || ''; } catch (e) {}
    var box = document.createElement('div');
    box.className = 'sent';
    box.setAttribute('role', 'status');
    document.body.appendChild(box);

    function link(href, en, ru) {
      var a = document.createElement('a');
      a.className = 'lede__link';
      a.href = href;
      a.appendChild(words(en, ru));
      return a;
    }
    function back() {
      if (document.hidden || !tapped) return;
      var mail = document.querySelector('.contact__mail a');
      var p = document.createElement('p');
      var x = document.createElement('button');
      [ words('Sent? I usually reply within a day.', 'Написали? Обычно отвечаю в течение дня.'),
        document.createElement('br'),
        words('Didn’t open? Try ', 'Не открылось? Вот '),
        link('tg://resolve?domain=vitnyr&text=' + (tapped.split('?text=')[1] || ''), 'the app', 'приложение'),
        words(' or ', ' и '),
        link(mail ? mail.href : 'mailto:igor@vitnyrcoach.com', 'email me', 'почта'),
        document.createTextNode('.')
      ].forEach(function (el) { p.appendChild(el); });
      x.type = 'button';
      x.className = 'sent__x';
      x.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>';
      x.appendChild(hiddenWords('Close', 'Закрыть'));
      x.addEventListener('click', function () {
        box.classList.remove('is-on');
        box.textContent = '';
        if (from) from.focus({ preventScroll: true });
      });
      box.textContent = '';
      box.appendChild(p);
      box.appendChild(x);
      box.classList.add('is-on');
      keep('');
    }
    // Delegated: the level test writes its link as it goes.
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="https://t.me/"]');
      if (a) { keep(a.href); from = a; }
    });
    document.addEventListener('visibilitychange', back);
    window.addEventListener('pageshow', back);
  }

  /* ---------- the level test's corner card (English page) ----------
     There from the first moment. Once the reader scrolls it sinks to its
     title and stays there, scrolling up included (a card that rose at every
     look back would be in the way); it opens again at the top of the page.
     Away at the footer, and while the reviews are in its corner: it lay over
     their names, their Pause and their arrows.
     Never for a reader who closed it, followed it or already has a sitting
     saved. Below 900px style.css hides it: the phone bar carries the link. */
  function initTestCard() {
    var card = document.querySelector('.test-card');
    if (!card) return;
    var KEY = 'vitnyr-test-card';
    try {
      if (localStorage.getItem(KEY) || localStorage.getItem('vitnyr-test-v2')) return;   // the second key is test.js's
    } catch (e) {}
    var away = {}, watching = [];
    // Two lines, not one, so a nudge of the wheel near the top can't flap it.
    function sink() {
      var y = window.scrollY;
      if (y > 80) card.classList.add('is-low');
      else if (y < 8) card.classList.remove('is-low');
    }
    sink();
    card.classList.add('is-on');
    window.addEventListener('scroll', sink, { passive: true });
    function awayWhile(selector, margin) {
      var el = document.querySelector(selector);
      if (!el || !('IntersectionObserver' in window)) return;
      var io = new IntersectionObserver(function (entries) {
        away[selector] = entries[entries.length - 1].isIntersecting;
        card.classList.toggle('is-on', !Object.keys(away).some(function (k) { return away[k]; }));
      }, { rootMargin: margin });
      io.observe(el);
      watching.push(io);
    }
    // The footer's own links are in that corner. The top margin reaches over
    // the whole page above, so a jump past the edge counts too.
    awayWhile('.foot-edge', '100000px 0px -64px 0px');
    // the window's last sixth: the title bar, and a little before it gets there
    awayWhile('#voices', '-84% 0px 0px 0px');
    function done() { try { localStorage.setItem(KEY, 'done'); } catch (e) {} }
    card.querySelector('.more-link').addEventListener('click', done);
    // Lying low with no pointer to hover it, a tap on the title brings it up.
    card.addEventListener('click', function (e) {
      if (!e.target.closest('a, button')) card.querySelector('.more-link').focus({ preventScroll: true });
    });
    card.querySelector('.test-card__x').addEventListener('click', function () {
      done();
      watching.forEach(function (io) { io.disconnect(); });
      card.classList.remove('is-on');
    });
  }

  /* ---------- footer: Yerevan clock and keyboard reach ----------
     "Yerevan · 14:32 local time", so a reader abroad can tell whether a
     message lands at a sensible hour; re-arms on each minute boundary. The
     footer is pinned under <main>, so a Tab into it from above would focus a
     link the reader can't see: on focus, go to the bottom first. */
  function initFoot() {
    var foot = document.querySelector('.foot');
    if (!foot) return;
    var clock = foot.querySelector('.foot__clock');
    var time = foot.querySelector('.foot__time');
    if (clock && time && window.Intl) {
      try {
        var fmt = new Intl.DateTimeFormat('en-GB', {
          timeZone: 'Asia/Yerevan', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
        });
        var tick = function () {
          var hm = fmt.format(new Date());
          time.textContent = hm;
          time.setAttribute('datetime', hm);
          clock.hidden = false;
          setTimeout(tick, 60000 - (Date.now() % 60000) + 50);
        };
        tick();
      } catch (err) { /* no Asia/Yerevan zone data: the line just reads "Yerevan" */ }
    }
    initFootClock(foot);
    foot.addEventListener('focusin', function () {
      if (getComputedStyle(foot).position !== 'sticky') return;
      var end = document.documentElement.scrollHeight - window.innerHeight;
      if (window.scrollY >= end - 2) return;
      if (lenis) lenis.scrollTo(end, { immediate: true });
      else window.scrollTo(0, end);
    });
  }

  /* The engraved chess clock: the reader's dial (the raised button) keeps
     Yerevan time; Igor's dial is stopped, its hands baked into the SVG. The
     hands are SVG transform attributes, not CSS transforms, so nothing here
     touches a reveal. Under reduced motion the second hand is hidden and the
     dial moves once a minute. */
  function initFootClock(foot) {
    if (!window.Intl) return;
    var fmt;
    try {
      fmt = new Intl.DateTimeFormat('en-GB', {
        timeZone: 'Asia/Yerevan', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23'
      });
    } catch (err) { return; }
    // Looked up each time: on the live site the drawing arrives after the page
    // (tools/build/engravings.js), and says so with vitnyr:engraved.
    var set = function () {
      var hands = foot.querySelectorAll('.vig__hand[data-side="you"]');
      if (!hands.length) return;
      var t = {};
      fmt.formatToParts(new Date()).forEach(function (p) { t[p.type] = +p.value; });
      var deg = {
        h: (t.hour % 12 + t.minute / 60) * 30,
        m: (t.minute + t.second / 60) * 6,
        s: t.second * 6
      };
      Array.prototype.forEach.call(hands, function (g) {
        g.setAttribute('transform', 'rotate(' + deg[g.getAttribute('data-hand')].toFixed(1) + ' ' + g.getAttribute('data-c') + ')');
      });
    };
    var tick = function () {
      set();
      var step = reduce ? 60000 : 1000;
      setTimeout(tick, step - (Date.now() % step) + 20);
    };
    tick();
    document.addEventListener('vitnyr:engraved', set);
  }

  /* ---------- "Test yourself" (English page) ----------
     The reader toggles the sentences that sound right, then checks. Each row
     shows its verdict and, for the wrong ones, the natural form; the score and
     the habits behind the misses read out in a polite live region. In a note,
     "Send me your score" carries the score into a prefilled Telegram message;
     the English page has no such link and ends on the full level test.
     Nothing is stored. Re-renders on a language switch. Wired before the
     reduced-motion return. */
  /* Chess §01, "three decisions": each row's two answers set data-state on
     its <details> (0 at rest, 1 the mistake, 2 the fix); CSS shows that
     board and result. The reader can switch answers; there is no score.
     One row open at a time: name="chess-mistakes" does it where the browser
     knows exclusive accordions, the toggle handler everywhere else. */
  function initDecisions() {
    var rows = document.querySelectorAll('.dec[data-state]');
    rows.forEach(function (row) {
      var buttons = row.querySelectorAll('[data-go]');
      buttons.forEach(function (b) {
        b.addEventListener('click', function () {
          row.setAttribute('data-state', b.getAttribute('data-go'));
          buttons.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        });
      });
      row.addEventListener('toggle', function () {
        if (!row.open) return;
        rows.forEach(function (o) { if (o !== row && o.open) o.open = false; });
      });
    });
  }

  /* Climbing §01, "one wall": one switch over the wall shows every row's
     mistake or every row's fix. The other sentence stays in the DOM. */
  function initWallSwitch() {
    document.querySelectorAll('.rungs[data-side]').forEach(function (wall) {
      var buttons = wall.querySelectorAll('.flip [data-side]');
      buttons.forEach(function (b) {
        b.addEventListener('click', function () {
          wall.setAttribute('data-side', b.getAttribute('data-side'));
          buttons.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        });
      });
    });
  }

  function initEarTest() {
    var root = document.querySelector('.ear');
    if (!root) return;
    var items = [].slice.call(root.querySelectorAll('.ear__item'));
    var check = root.querySelector('.ear__check');
    var again = root.querySelector('.ear__again');
    var result = root.querySelector('.ear__result');
    var scoreEl = root.querySelector('.ear__score');
    var habitEl = root.querySelector('.ear__habit');
    var send = root.querySelector('.ear__send');
    if (!items.length || !check || !again || !result || !scoreEl || !habitEl) return;
    var baseHref = send && send.getAttribute('href');
    var checked = false;
    var T = {
      en: {
        score: function (n, t) { return 'You judged ' + n + ' of ' + t + ' correctly.'; },
        missed: 'missed: this one isn’t natural',
        natural: 'missed: this one is natural',
        habits: function (l) { return 'What tripped you: ' + l + '.'; },
        strict: 'No wrong sentence got past you; you were stricter than English is.',
        clean: 'All correct. Saying it under pressure is the next skill, and that’s where a lesson starts.'
      },
      ru: {
        score: function (n, t) { return 'Вы верно оценили ' + n + ' из ' + t + '.'; },
        missed: 'мимо: так не говорят',
        natural: 'мимо: так говорят',
        habits: function (l) { return 'Где вы споткнулись: ' + l + '.'; },
        strict: 'Ни одна ошибка не прошла мимо; вы оказались строже самого английского.',
        clean: 'Всё верно. Следующий шаг — не ошибаться и в живом разговоре, с этого и начинается занятие.'
      }
    };
    function lang() { return document.documentElement.getAttribute('data-lang') === 'ru' ? 'ru' : 'en'; }
    function pick(li) { return li.querySelector('.ear__pick'); }

    items.forEach(function (li) {
      var b = pick(li);
      b.addEventListener('click', function () {
        if (checked) return;
        b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
      });
    });

    function render() {
      if (!checked) return;
      var l = lang(), t = T[l], hits = 0, habits = [], strict = false;
      items.forEach(function (li) {
        var right = li.getAttribute('data-right') === 'true';
        var ok = (pick(li).getAttribute('aria-pressed') === 'true') === right;
        var v = li.querySelector('.ear__verdict');
        var fix = li.querySelector('.ear__fix');
        if (fix) fix.hidden = false;
        li.classList.toggle('is-miss', !ok);
        if (ok) { hits++; v.hidden = true; v.textContent = ''; return; }
        v.hidden = false;
        v.textContent = right ? t.natural : t.missed;
        if (right) strict = true;
        else habits.push(li.getAttribute('data-habit-' + l));
      });
      scoreEl.textContent = t.score(hits, items.length);
      habitEl.textContent = habits.length ? t.habits(habits.join(', ')) : (strict ? t.strict : t.clean);
      if (!send) return;
      // A note's test names itself in the message (data-msg-en/-ru, {n}/{t}),
      // so Igor can tell which note a message came from.
      var msg = root.getAttribute('data-msg-' + l).replace('{n}', hits).replace('{t}', items.length);
      send.setAttribute('href', 'https://t.me/vitnyr?text=' + encodeURIComponent(msg));
    }

    check.addEventListener('click', function () {
      checked = true;
      root.classList.add('is-checked');
      items.forEach(function (li) { pick(li).disabled = true; });
      check.hidden = true;
      again.hidden = false;
      result.hidden = false;
      render();
      scoreEl.setAttribute('tabindex', '-1');
      scoreEl.focus({ preventScroll: true });   // the button that had focus just left the page
    });
    again.addEventListener('click', function () {
      checked = false;
      root.classList.remove('is-checked');
      items.forEach(function (li) {
        var b = pick(li);
        b.disabled = false;
        b.setAttribute('aria-pressed', 'false');
        li.classList.remove('is-miss');
        li.querySelector('.ear__verdict').hidden = true;
        var fix = li.querySelector('.ear__fix');
        if (fix) fix.hidden = true;
      });
      result.hidden = true;
      again.hidden = true;
      check.hidden = false;
      if (send) send.setAttribute('href', baseHref);
      pick(items[0]).focus();
    });
    document.addEventListener('vitnyr:langchange', render);
  }

  /* ---------- method cards ----------
     A discipline page's five method cards scroll sideways below 1100px. A
     scroller has to be reachable by keyboard (arrow keys then scroll it), but
     only while it actually scrolls: on a wide screen it would be a tab stop
     that does nothing. */
  function initMethodCards() {
    var row = document.querySelector('.mechanisms--cards');
    if (!row) return;
    function sync() {
      if (row.scrollWidth > row.clientWidth + 1) row.setAttribute('tabindex', '0');
      else row.removeAttribute('tabindex');
    }
    sync();
    if ('ResizeObserver' in window) new ResizeObserver(sync).observe(row);
    else window.addEventListener('resize', sync);
  }

  /* ---------- last resort ----------
     Anything on screen that is still hidden gets shown outright. A missed
     reveal must never cost someone the content. Read pass first, then write,
     so one stuck element doesn't cause a layout thrash down the whole page. */
  var sweepTimer = 0;
  function failsafe() {
    // The same line the observer uses, not the full viewport: an element
    // sitting in the bottom 20% is being held back on purpose, and forcing it
    // in would cost it the animation it was about to get.
    var line = (window.innerHeight || 0) * 0.8;
    var stuck = [];
    document.querySelectorAll('.reveal').forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < line && r.bottom > 0 && parseFloat(getComputedStyle(el).opacity) < 0.05) stuck.push(el);
    });
    stuck.forEach(function (el) { el.classList.add('is-in'); });
  }
  // Re-armed rather than one-shot: a language switch brings a different set of
  // elements on screen, all of them after this sweep would have come and gone.
  function armFailsafe() { clearTimeout(sweepTimer); sweepTimer = setTimeout(failsafe, 2500); }

  /* ---------- go ---------- */
  buildReveals();
  initOrigin();
  initCursor();
  initMagnetic();
  initVoices();

  // The mark draws itself in CSS on the visit's first page; from here on
  // theme.js reads this and it is simply there.
  try { sessionStorage.setItem('vitnyr-mark-drawn', '1'); } catch (e) {}

  watchHero();
  whenRendering(armFailsafe);
  document.addEventListener('vitnyr:langchange', function () {
    watchHero();
    whenRendering(armFailsafe);
  });
})();
