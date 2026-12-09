/* Open Graph and meta tag previewer: reads a page's title, description, Open Graph and X (Twitter) tags
   through /php/og-fetch.php (or pasted HTML), checks them against ogp.me, Meta's and X's documentation,
   and draws approximate previews for Google, LinkedIn, Facebook, X and WhatsApp. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc;
  function item(l, t) { return '<li class="al-' + l + '"><span class="al-ic" aria-hidden="true">' + { ok: '✓', warn: '!', fail: '✕', info: 'i' }[l] + '</span><span>' + t + '</span></li>'; }
  function code(s) { return '<code>' + esc(s) + '</code>'; }
  function parse(html, base) {
    var d = new DOMParser().parseFromString(html, 'text/html'), m = {};
    Array.prototype.forEach.call(d.querySelectorAll('meta'), function (el) {
      var k = (el.getAttribute('property') || el.getAttribute('name') || '').toLowerCase(), v = el.getAttribute('content');
      if (k && v !== null && m[k] === undefined) { m[k] = v.trim(); }
    });
    function link(rel) { var el = d.querySelector('link[rel~="' + rel + '"]'); return el ? abs(el.getAttribute('href'), base) : ''; }
    return { title: (d.querySelector('title') || {}).textContent || '', m: m, canonical: link('canonical'), icon: link('icon') || link('apple-touch-icon'),
      lang: d.documentElement.getAttribute('lang') || '', ld: d.querySelectorAll('script[type="application/ld+json"]').length, base: base };
  }
  function abs(u, base) { if (!u) { return ''; } try { return new URL(u, base || undefined).href; } catch (e) { return u; } }
  function host(u) { try { return new URL(u).hostname.replace(/^www\./, ''); } catch (e) { return ''; } }
  function cut(s, n) { s = (s || '').replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : s; }

  function render(p, img, fetched) {
    var m = p.m, title = m['og:title'] || m['twitter:title'] || p.title, desc = m['og:description'] || m['twitter:description'] || m.description || '';
    var image = abs(m['og:image'] || m['og:image:url'] || m['og:image:secure_url'] || m['twitter:image'], p.base), url = m['og:url'] || p.canonical || p.base || '', h = host(url) || host(p.base);
    var card = (m['twitter:card'] || '').toLowerCase(), C = [];
    // ---------- checks ----------
    ['og:title', 'og:type', 'og:image', 'og:url'].forEach(function (k) { C.push(m[k] ? item('ok', code(k) + ' is set.') : item(k === 'og:image' ? 'fail' : 'warn', code(k) + ' is missing. ogp.me lists it as one of the four required properties.')); });
    C.push(m['og:description'] ? item('ok', code('og:description') + ' is set.') : item('warn', 'No ' + code('og:description') + '; services fall back to the meta description or the page text.'));
    C.push(p.title ? item(p.title.length > 60 ? 'info' : 'ok', 'Title: ' + p.title.length + ' characters' + (p.title.length > 60 ? '. Google usually cuts titles around 60 characters (it measures pixels, not characters).' : '.')) : item('fail', 'No ' + code('<title>') + '.'));
    C.push(m.description ? item(m.description.length > 160 ? 'info' : 'ok', 'Meta description: ' + m.description.length + ' characters' + (m.description.length > 160 ? '. Google usually shows about 150–160 characters.' : '.')) : item('warn', 'No meta description. Google writes its own snippet from the page.'));
    if (image && !/^https?:\/\//.test(m['og:image'] || m['twitter:image'] || '')) { C.push(item('warn', 'The image address is relative. Use a full https:// URL; some services don’t resolve relative ones.')); }
    if (image && /^http:/.test(image)) { C.push(item('warn', 'The image is served over http, not https.')); }
    if (img) {
      if (img.error || img.status !== 200) { C.push(item('fail', 'The image didn’t load from our server: ' + esc(img.error || 'HTTP ' + img.status) + '.')); }
      else if (img.width) {
        var r = img.width / img.height;
        C.push(item(img.width >= 1200 && img.height >= 630 ? 'ok' : img.width >= 600 ? 'warn' : 'fail', 'Image ' + img.width + ' × ' + img.height + ' (' + r.toFixed(2) + ':1), ' + T.formatBytes(img.bytes || 0) + '. Meta recommends at least 1200 × 630 and close to 1.91:1; X’s large card uses 2:1.'));
        if (img.bytes > 5 * 1024 * 1024) { C.push(item('warn', 'Over 5 MB: X won’t use images that large (Meta’s limit is 8 MB).')); }
        if (/svg/.test(img.mime || img.type)) { C.push(item('fail', 'SVG images aren’t supported for link previews; use PNG, JPEG or WebP.')); }
      } else if (img.tooLarge) { C.push(item('fail', 'The image is larger than 8 MB, Meta’s limit.')); }
      if (!m['og:image:width'] || !m['og:image:height']) { C.push(item('info', 'Add ' + code('og:image:width') + ' and ' + code('og:image:height') + ' so Facebook can show the image on the first share without downloading it first.')); }
    }
    if (!m['og:image:alt'] && image) { C.push(item('info', 'No ' + code('og:image:alt') + ' (a text description of the image for screen reader users).')); }
    C.push(card ? item('ok', code('twitter:card') + ' is ' + code(card) + '.') : item('info', 'No ' + code('twitter:card') + '. X shows a small summary card or none; add ' + code('<meta name="twitter:card" content="summary_large_image">') + ' for a large image.'));
    if (fetched && fetched.robots && /noindex|none/i.test(fetched.robots)) { C.push(item('warn', 'The page sends ' + code('X-Robots-Tag: ' + fetched.robots) + '.')); }
    if (p.m.robots && /noindex/i.test(p.m.robots)) { C.push(item('warn', 'The page has ' + code('<meta name="robots" content="' + p.m.robots + '">') + ', so search engines won’t index it.')); }
    if (fetched && fetched.hops && fetched.hops.length) { C.push(item('info', 'Redirected ' + fetched.hops.length + ' time' + (fetched.hops.length === 1 ? '' : 's') + ': ' + fetched.hops.map(function (x) { return x.status; }).join(', ') + ' → ' + esc(fetched.url))); }
    C.push(item('info', p.ld ? p.ld + ' JSON-LD structured data block' + (p.ld === 1 ? '' : 's') + '.' : 'No JSON-LD structured data.'));
    // ---------- previews (approximate) ----------
    var pic = image ? '<img src="' + esc(image) + '" alt="" loading="lazy" referrerpolicy="no-referrer">' : '<div class="og-noimg">No image</div>';
    var prev = '<div class="og-grid">' +
      '<section class="og-p"><p class="og-p-h">Google</p><div class="og-g"><p class="og-g-site">' + (p.icon ? '<img src="' + esc(p.icon) + '" alt="" width="18" height="18" referrerpolicy="no-referrer">' : '') + esc(h) + '</p><p class="og-g-t">' + esc(cut(p.title || title, 60)) + '</p><p class="og-g-d">' + esc(cut(m.description || '', 158)) + '</p></div></section>' +
      '<section class="og-p"><p class="og-p-h">LinkedIn</p><div class="og-li">' + pic + '<p class="og-li-t">' + esc(cut(title, 90)) + '</p><p class="og-li-s">' + esc(h) + '</p></div></section>' +
      '<section class="og-p"><p class="og-p-h">Facebook</p><div class="og-fb">' + pic + '<p class="og-fb-s">' + esc(h.toUpperCase()) + '</p><p class="og-fb-t">' + esc(cut(title, 88)) + '</p><p class="og-fb-d">' + esc(cut(desc, 110)) + '</p></div></section>' +
      '<section class="og-p"><p class="og-p-h">X' + (card === 'summary' ? ' (small card)' : '') + '</p><div class="og-x' + (card === 'summary' || !card ? ' og-x-small' : '') + '">' + pic + '<p class="og-x-t">' + esc(cut(m['twitter:title'] || title, 70)) + '</p><p class="og-x-s">' + esc(h) + '</p></div></section>' +
      '<section class="og-p"><p class="og-p-h">WhatsApp</p><div class="og-wa">' + pic + '<div><p class="og-wa-t">' + esc(cut(title, 70)) + '</p><p class="og-wa-d">' + esc(cut(desc, 90)) + '</p><p class="og-wa-s">' + esc(h) + '</p></div></div></section>' +
      '</div><p class="og-note">Approximate: each service draws its own preview, caches it, and changes its layout from time to time.</p>';
    var tags = Object.keys(m).filter(function (k) { return /^(og:|twitter:|description$|robots$|theme-color$)/.test(k); }).sort();
    var list = '<details class="al-raw"><summary>All ' + tags.length + ' tags found</summary><table class="ua-table"><tbody>' + tags.map(function (k) { return '<tr><th scope="row">' + esc(k) + '</th><td>' + esc(m[k]) + '</td></tr>'; }).join('') + '</tbody></table></details>';
    var lv = /al-fail/.test(C.join('')) ? 'fail' : /al-warn/.test(C.join('')) ? 'warn' : 'ok';
    $('og-out').innerHTML = prev + '<section class="al-card al-card-' + lv + '"><header class="al-card-h"><h3 class="fs-h6 m-0">Checks</h3><span class="al-badge al-badge-' + lv + '">' + { ok: 'Looks good', warn: 'Works, with warnings', fail: 'Problems found' }[lv] + '</span></header><ul class="al-list">' + C.join('') + '</ul>' + list + '</section>';
  }
  function api(params) {
    return fetch('/php/og-fetch.php?' + params, { cache: 'no-store' }).then(function (r) { return r.json().then(function (j) { if (!r.ok) { throw new Error(j.error || 'HTTP ' + r.status); } return j; }); });
  }
  $('og-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var u = $('og-url').value.trim(); if (!u) { return; }
    T.status($('og-status'), ''); T.setParams({ u: u });
    $('og-go').disabled = true; $('og-out').innerHTML = '<p class="al-muted">Loading the page…</p>';
    api('mode=page&url=' + encodeURIComponent(u)).then(function (r) {
      if (r.error) { throw new Error(r.error); }
      if (r.status !== 200) { throw new Error('The page answered HTTP ' + r.status + '.'); }
      if (!/html/i.test(r.type)) { throw new Error('That address returned ' + (r.type || 'no content type') + ', not an HTML page.'); }
      var p = parse(r.html, r.url), im = abs(p.m['og:image'] || p.m['og:image:url'] || p.m['twitter:image'], r.url);
      render(p, null, r);
      if (im) { return api('mode=image&url=' + encodeURIComponent(im)).then(function (img) { render(p, img, r); }, function () { render(p, { error: 'could not be checked' }, r); }); }
    }).catch(function (err) { $('og-out').innerHTML = ''; T.status($('og-status'), err.message, 'error'); })
      .then(function () { $('og-go').disabled = false; });
  });
  $('og-pgo').addEventListener('click', function () {
    var h = $('og-html').value; if (!h.trim()) { return; } T.status($('og-status'), '');
    var p = parse(h, null); render(p, null, null);
  });
  var q = T.getParams().u; if (q) { $('og-url').value = q; }
}());
