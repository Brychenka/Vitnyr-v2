/* Puts the engravings back into the page. tools/build/site.py moves the large
   ones to files of their own and leaves an empty <svg data-engraving="file">
   with its viewBox, so nothing shifts when the lines arrive. Each is fetched
   when the reader is within a screen of it, the rest once the page has loaded,
   and lands inside the same <svg>: every style and every script that reads the
   drawing works as if it had been there. Written into the built pages by
   site.py; the source files don't use it. */
(function () {
  var asked = {};
  function load(svg, priority) {
    var file = svg.getAttribute('data-engraving');
    if (!file || asked[file]) return;
    asked[file] = true;
    fetch(file, { priority: priority }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).then(function (text) {
      var t = document.createElement('template');
      t.innerHTML = text;
      // every copy of it: a figure opened full screen may be waiting too
      document.querySelectorAll('svg[data-engraving="' + file + '"]').forEach(function (el) {
        var lines = t.content.firstElementChild.cloneNode(true);
        el.removeAttribute('data-engraving');
        while (lines.firstChild) el.appendChild(lines.firstChild);
      });
      document.dispatchEvent(new CustomEvent('vitnyr:engraved'));
    }).catch(function () { asked[file] = false; });
  }
  function rest() {
    document.querySelectorAll('svg[data-engraving]').forEach(function (svg) { load(svg, 'low'); });
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { io.unobserve(e.target); load(e.target, 'auto'); }
      });
    }, { rootMargin: '800px 0px' });
    document.querySelectorAll('svg[data-engraving]').forEach(function (svg) { io.observe(svg); });
  }
  addEventListener('load', function () {
    if ('requestIdleCallback' in window) requestIdleCallback(rest, { timeout: 3000 });
    else setTimeout(rest, 1000);
  });
})();
