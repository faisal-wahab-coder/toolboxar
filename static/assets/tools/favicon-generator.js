/* Favicon generator: favicon.ico (16, 32, 48), favicon.svg, apple-touch-icon (180), 192/512 and maskable
   512 icons and a web app manifest, from an image or from text, all made in the browser. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc;
  var img = null, svgText = null, mode = 'img';

  // ---------- drawing ----------
  function o() { return { bg: $('fv-bg').value, tc: $('fv-tc').value, pad: +$('fv-pad').value / 100, tr: $('fv-transparent').checked, text: $('fv-text').value.trim() || 'A',
    shape: $('fv-shape').value, weight: $('fv-weight').value }; }
  function shapePath(x, s, shape) {
    x.beginPath();
    if (shape === 'circle') { x.arc(s / 2, s / 2, s / 2, 0, Math.PI * 2); }
    else if (shape === 'round') { var r = s * 0.2; x.moveTo(r, 0); x.arcTo(s, 0, s, s, r); x.arcTo(s, s, 0, s, r); x.arcTo(0, s, 0, 0, r); x.arcTo(0, 0, s, 0, r); }
    else { x.rect(0, 0, s, s); }
  }
  // kind: 'tab' (browser icons), 'solid' (apple-touch, any-purpose app icons), 'mask' (maskable: content inside the 40% radius safe zone)
  function draw(s, kind) {
    var c = document.createElement('canvas'), x = c.getContext('2d'), v = o();
    c.width = c.height = s;
    x.imageSmoothingQuality = 'high';
    if (mode === 'txt') {
      if (kind === 'tab' || kind === 'any') { shapePath(x, s, v.shape); x.fillStyle = v.bg; x.fill(); } else { x.fillStyle = v.bg; x.fillRect(0, 0, s, s); }
      var box = kind === 'mask' ? s * 0.56 : s * (1 - 2 * v.pad) * (v.shape === 'circle' ? 0.82 : 0.9), size = box;
      x.fillStyle = v.tc; x.textAlign = 'center'; x.textBaseline = 'middle';
      do { x.font = v.weight + ' ' + size + 'px Montserrat, "Segoe UI", Roboto, Arial, "Apple Color Emoji", "Segoe UI Emoji", sans-serif'; size -= Math.max(1, s / 64); }
      while ((x.measureText(v.text).width > box || size > box * 0.9) && size > 4);
      x.fillText(v.text, s / 2, s / 2 + s * 0.03);
      return c;
    }
    var solid = kind !== 'tab' || !v.tr;
    if (solid) { x.fillStyle = v.bg; x.fillRect(0, 0, s, s); }
    var inner = kind === 'mask' ? s * 0.56 : s * (1 - 2 * v.pad);
    var iw = img.width || 512, ih = img.height || 512, k = Math.min(inner / iw, inner / ih);
    x.drawImage(img, (s - iw * k) / 2, (s - ih * k) / 2, iw * k, ih * k);
    return c;
  }
  function png(c) { return new Promise(function (res) { c.toBlob(function (b) { b.arrayBuffer().then(function (a) { res(new Uint8Array(a)); }); }, 'image/png'); }); }
  function ico(list) { // ICO with PNG-compressed entries
    var head = 6 + 16 * list.length, total = head + list.reduce(function (s, e) { return s + e.data.length; }, 0);
    var out = new Uint8Array(total), dv = new DataView(out.buffer), off = head;
    dv.setUint16(0, 0, true); dv.setUint16(2, 1, true); dv.setUint16(4, list.length, true);
    list.forEach(function (e, i) {
      var p = 6 + i * 16;
      dv.setUint8(p, e.size >= 256 ? 0 : e.size); dv.setUint8(p + 1, e.size >= 256 ? 0 : e.size); dv.setUint16(p + 4, 1, true); dv.setUint16(p + 6, 32, true);
      dv.setUint32(p + 8, e.data.length, true); dv.setUint32(p + 12, off, true);
      out.set(e.data, off); off += e.data.length;
    });
    return out;
  }
  function textSvg() {
    var v = o(), shape = v.shape === 'circle' ? '<circle cx="50" cy="50" r="50" fill="' + v.bg + '"/>' : '<rect width="100" height="100"' + (v.shape === 'round' ? ' rx="20"' : '') + ' fill="' + v.bg + '"/>';
    var fs = Math.round(100 * (1 - 2 * v.pad) * (v.text.length > 2 ? 0.42 : v.text.length === 2 ? 0.55 : 0.75));
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + shape + '<text x="50" y="53" text-anchor="middle" dominant-baseline="middle" font-family="Montserrat, Segoe UI, Roboto, Arial, sans-serif" font-weight="' + v.weight + '" font-size="' + fs + '" fill="' + v.tc + '">' + esc(v.text) + '</text></svg>\n';
  }

  // ---------- preview and snippet ----------
  function snippet() {
    var hasSvg = mode === 'txt' || !!svgText;
    return '<link rel="icon" href="/favicon.ico" sizes="32x32">\n' + (hasSvg ? '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n' : '') +
      '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n<meta name="theme-color" content="' + $('fv-theme').value + '">';
  }
  function manifest() {
    var name = $('fv-name').value.trim() || 'My site';
    return JSON.stringify({ name: name, short_name: name.slice(0, 12), icons: [
      { src: '/icon-192.png', sizes: '192x192', type: 'image/png' },
      { src: '/icon-512.png', sizes: '512x512', type: 'image/png' },
      { src: '/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' }
    ], theme_color: $('fv-theme').value, background_color: $('fv-bg').value, display: 'standalone' }, null, 2) + '\n';
  }
  function ready() { return mode === 'txt' || !!img; }
  function preview() {
    $('fv-code').textContent = snippet();
    $('fv-tabt').textContent = $('fv-name').value.trim() || 'My site';
    if (!ready()) { $('fv-zip').disabled = true; return; }
    var items = [[16, 'tab', 'favicon 16'], [32, 'tab', 'favicon 32'], [48, 'tab', 'favicon 48'], [180, 'solid', 'apple-touch-icon 180'], [192, 'any', 'icon 192'], [512, 'mask', 'maskable 512']];
    $('fv-preview').innerHTML = '';
    items.forEach(function (it) {
      var c = draw(it[0], it[1]), f = document.createElement('figure'); f.className = 'fv-fig';
      c.style.width = c.style.height = Math.min(it[0], it[0] < 64 ? it[0] * 2 : 96) + 'px';
      if (it[0] < 64) { c.style.imageRendering = 'pixelated'; }
      f.appendChild(c);
      if (it[1] === 'mask') { var ring = document.createElement('span'); ring.className = 'fv-safe'; ring.title = 'Safe zone: anything outside the circle may be cut off'; f.appendChild(ring); }
      var cap = document.createElement('figcaption'); cap.textContent = it[2]; f.appendChild(cap);
      $('fv-preview').appendChild(f);
    });
    var tab = draw(32, 'tab'); tab.style.width = tab.style.height = '16px'; $('fv-tabic').innerHTML = ''; $('fv-tabic').appendChild(tab);
    $('fv-zip').disabled = false;
  }

  // ---------- download ----------
  $('fv-zip').addEventListener('click', function () {
    var b = this; b.disabled = true; b.textContent = 'Making ZIP…';
    Promise.all([png(draw(16, 'tab')), png(draw(32, 'tab')), png(draw(48, 'tab')), png(draw(180, 'solid')), png(draw(192, 'any')), png(draw(512, 'any')), png(draw(512, 'mask'))]).then(function (p) {
      var files = [
        { name: 'favicon.ico', data: ico([{ size: 16, data: p[0] }, { size: 32, data: p[1] }, { size: 48, data: p[2] }]) },
        { name: 'apple-touch-icon.png', data: p[3] }, { name: 'icon-192.png', data: p[4] }, { name: 'icon-512.png', data: p[5] }, { name: 'icon-maskable-512.png', data: p[6] },
        { name: 'site.webmanifest', data: manifest() },
        { name: 'README.txt', data: 'Made with https://toolboxar.com/favicon-generator/\n\nPut these files in your site\'s root folder and add this to every page\'s <head>:\n\n' + snippet() + '\n' }
      ];
      if (mode === 'txt') { files.push({ name: 'favicon.svg', data: textSvg() }); } else if (svgText) { files.push({ name: 'favicon.svg', data: svgText }); }
      T.download('favicons.zip', T.zip(files));
    }).catch(function (e) { T.status($('fv-status'), 'Could not make the ZIP: ' + e.message, 'error'); })
      .then(function () { b.disabled = false; b.textContent = 'Download ZIP'; });
  });

  // ---------- input ----------
  function load(file) {
    if (!file || !/^image\/(png|jpeg|webp|svg\+xml)$/.test(file.type)) { T.status($('fv-status'), 'Choose a PNG, JPG, WebP or SVG image.', 'error'); return; }
    svgText = null;
    if (file.type === 'image/svg+xml') { file.text().then(function (t) { svgText = /<script|on\w+=/i.test(t) ? null : t; }); }
    var r = new FileReader(), i = new Image();
    i.onload = function () {
      img = i;
      var small = Math.min(i.width, i.height) < 256 && file.type !== 'image/svg+xml', sq = Math.abs(i.width - i.height) > 2 && file.type !== 'image/svg+xml';
      T.status($('fv-status'), file.name + ': ' + (i.width || '?') + ' × ' + (i.height || '?') + (small ? '. Small: the 512 px icons will look soft.' : '') + (sq ? ' Not square: it’s centred with space around it.' : ''), small ? 'error' : 'ok');
      preview();
    };
    i.onerror = function () { T.status($('fv-status'), 'That file could not be read as an image.', 'error'); };
    r.onload = function () { i.src = r.result; }; r.readAsDataURL(file);
  }
  $('fv-file').addEventListener('change', function () { load(this.files[0]); this.value = ''; });
  var drop = $('fv-drop');
  ['dragenter', 'dragover'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('is-over'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('is-over'); }); });
  drop.addEventListener('drop', function (e) { load(e.dataTransfer.files[0]); });
  function setMode(m) {
    mode = m;
    $('fv-m-img').className = 'td-chip' + (m === 'img' ? ' is-on' : ''); $('fv-m-img').setAttribute('aria-selected', m === 'img' ? 'true' : 'false');
    $('fv-m-txt').className = 'td-chip' + (m === 'txt' ? ' is-on' : ''); $('fv-m-txt').setAttribute('aria-selected', m === 'txt' ? 'true' : 'false');
    $('fv-p-img').hidden = m !== 'img'; $('fv-p-txt').hidden = m !== 'txt';
    preview();
  }
  $('fv-m-img').addEventListener('click', function () { setMode('img'); });
  $('fv-m-txt').addEventListener('click', function () { setMode('txt'); });
  ['fv-bg', 'fv-tc', 'fv-pad', 'fv-transparent', 'fv-text', 'fv-shape', 'fv-weight', 'fv-name', 'fv-theme'].forEach(function (id) {
    $(id).addEventListener('input', function () { if (id === 'fv-pad') { $('fv-pad-v').textContent = this.value; } preview(); });
    $(id).addEventListener('change', preview);
  });
  $('fv-copy').addEventListener('click', function () { T.copy(snippet(), this); });
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(preview); }
  preview();
}());
