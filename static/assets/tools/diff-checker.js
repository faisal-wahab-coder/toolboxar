/* Diff checker: line diff with word-level highlights, side by side or unified, for text or JSON.
   Uses jsdiff (vendor/diff.min.js, BSD-3-Clause). Everything runs in the browser. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, D = window.Diff;
  var CONTEXT = 3, MAX = 2000000; // characters per side
  var lastPatch = '';

  function sortKeys(v) {
    if (Array.isArray(v)) { return v.map(sortKeys); }
    if (v && typeof v === 'object') {
      var o = {};
      Object.keys(v).sort().forEach(function (k) { o[k] = sortKeys(v[k]); });
      return o;
    }
    return v;
  }
  function prep(text, which) {
    if ($('df-mode').value !== 'json' || !text.trim()) { return text; }
    try { return JSON.stringify(sortKeys(JSON.parse(text)), null, 2) + '\n'; }
    catch (e) { throw new Error(which + ' is not valid JSON: ' + e.message); }
  }
  function splitLines(s) { // lines without their line breaks; a final newline doesn't add an empty line
    if (s === '') { return []; }
    var a = s.replace(/\r\n?/g, '\n').split('\n');
    if (a[a.length - 1] === '') { a.pop(); }
    return a;
  }

  // ---------- diff into rows ----------
  // row: {t: 'same'|'del'|'add'|'mod', a: line|null, b: line|null, na, nb}
  function rows(A, B, opts) {
    var parts = D.diffLines(A, B, { comparator: opts.cmp });
    var out = [], na = 0, nb = 0, al = splitLines(A), bl = splitLines(B);
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i], n = p.count;
      if (!p.added && !p.removed) {
        for (var k = 0; k < n; k++) { out.push({ t: 'same', a: al[na], b: bl[nb], na: ++na, nb: ++nb }); }
      } else if (p.removed && parts[i + 1] && parts[i + 1].added) { // a changed block: pair lines up
        var m = parts[i + 1].count, j;
        for (j = 0; j < Math.max(n, m); j++) {
          var hasA = j < n, hasB = j < m;
          out.push({ t: hasA && hasB ? 'mod' : hasA ? 'del' : 'add', a: hasA ? al[na] : null, b: hasB ? bl[nb] : null,
            na: hasA ? ++na : null, nb: hasB ? ++nb : null });
        }
        i++;
      } else if (p.removed) {
        for (var r = 0; r < n; r++) { out.push({ t: 'del', a: al[na], b: null, na: ++na, nb: null }); }
      } else {
        for (var s = 0; s < n; s++) { out.push({ t: 'add', a: null, b: bl[nb], na: null, nb: ++nb }); }
      }
    }
    return out;
  }
  function comparator(opts) { // lines compare equal after these normalisations; a missing final line break never counts
    return function (l, r) {
      l = l.replace(/\n$/, ''); r = r.replace(/\n$/, '');
      if (opts.ws) { l = l.replace(/\s+/g, ' ').trim(); r = r.replace(/\s+/g, ' ').trim(); }
      if (opts.ic) { l = l.toLowerCase(); r = r.toLowerCase(); }
      return l === r;
    };
  }
  function words(a, b, opts) { // html for both sides with changed words marked
    var parts = D.diffWordsWithSpace(a, b, { ignoreCase: opts.ic }), ha = '', hb = '';
    parts.forEach(function (p) {
      var v = T.esc(p.value);
      if (p.added) { hb += '<ins>' + v + '</ins>'; }
      else if (p.removed) { ha += '<del>' + v + '</del>'; }
      else { ha += v; hb += v; }
    });
    return [ha, hb];
  }

  // ---------- rendering ----------
  function cell(n, html, cls) {
    return '<td class="df-n">' + (n === null ? '' : n) + '</td><td class="df-c ' + cls + '">' + (html === null ? '' : html || '&#8203;') + '</td>';
  }
  function renderRow(r, view, opts) {
    var ha = r.a === null ? null : T.esc(r.a), hb = r.b === null ? null : T.esc(r.b);
    if (r.t === 'mod') { var w = words(r.a, r.b, opts); ha = w[0]; hb = w[1]; }
    if (view === 'split') {
      var ca = r.t === 'same' ? '' : r.a === null ? 'df-blank' : 'df-del', cb = r.t === 'same' ? '' : r.b === null ? 'df-blank' : 'df-add';
      return '<tr>' + cell(r.na, ha, ca) + cell(r.nb, hb, cb) + '</tr>';
    }
    var h = '';
    if (r.t === 'same') { return '<tr><td class="df-n">' + r.na + '</td><td class="df-n">' + r.nb + '</td><td class="df-s"> </td><td class="df-c">' + (ha || '&#8203;') + '</td></tr>'; }
    if (r.a !== null) { h += '<tr><td class="df-n">' + r.na + '</td><td class="df-n"></td><td class="df-s df-del">−</td><td class="df-c df-del">' + (ha || '&#8203;') + '</td></tr>'; }
    if (r.b !== null) { h += '<tr><td class="df-n"></td><td class="df-n">' + r.nb + '</td><td class="df-s df-add">+</td><td class="df-c df-add">' + (hb || '&#8203;') + '</td></tr>'; }
    return h;
  }
  function render(list, view, opts) {
    // hide long runs of unchanged lines, keeping CONTEXT lines around each change
    var keep = list.map(function () { return false; });
    list.forEach(function (r, i) {
      if (r.t !== 'same') { for (var k = Math.max(0, i - CONTEXT); k <= Math.min(list.length - 1, i + CONTEXT); k++) { keep[k] = true; } }
    });
    var cols = 4, html = [], i = 0;
    while (i < list.length) {
      if (keep[i] && view === 'unified' && list[i].t !== 'same') { // a run of changes: all removed lines, then all added
        var dels = [], adds = [];
        while (i < list.length && list[i].t !== 'same') {
          var r = list[i], w = r.t === 'mod' ? words(r.a, r.b, opts) : [r.a === null ? null : T.esc(r.a), r.b === null ? null : T.esc(r.b)];
          if (r.a !== null) { dels.push('<tr><td class="df-n">' + r.na + '</td><td class="df-n"></td><td class="df-s df-del">−</td><td class="df-c df-del">' + (w[0] || '&#8203;') + '</td></tr>'); }
          if (r.b !== null) { adds.push('<tr><td class="df-n"></td><td class="df-n">' + r.nb + '</td><td class="df-s df-add">+</td><td class="df-c df-add">' + (w[1] || '&#8203;') + '</td></tr>'); }
          i++;
        }
        html.push(dels.join('') + adds.join(''));
        continue;
      }
      if (keep[i]) { html.push(renderRow(list[i], view, opts)); i++; continue; }
      var j = i; while (j < list.length && !keep[j]) { j++; }
      var hidden = list.slice(i, j).map(function (r) { return renderRow(r, view, opts); }).join('');
      html.push('</tbody><tbody class="df-fold"><tr><td colspan="' + cols + '"><button type="button" class="df-more">Show ' + (j - i) + ' unchanged line' + (j - i === 1 ? '' : 's') + '</button></td></tr></tbody><tbody class="df-hidden" hidden>' + hidden + '</tbody><tbody>');
      i = j;
    }
    var cg = view === 'split' ? '<colgroup><col class="df-cn"><col><col class="df-cn"><col></colgroup>' : '<colgroup><col class="df-cn"><col class="df-cn"><col class="df-cs"><col></colgroup>';
    return '<table class="df-table df-' + view + '">' + cg + '<tbody>' + html.join('') + '</tbody></table>';
  }

  // ---------- run ----------
  function run() {
    var a = $('df-a').value, b = $('df-b').value, out = $('df-out');
    T.status($('df-status'), '');
    $('df-patch').disabled = $('df-copy').disabled = true; lastPatch = '';
    $('df-stats').textContent = '';
    if (!a && !b) { out.innerHTML = '<p class="df-empty">Paste text in both boxes to see the differences.</p>'; return; }
    if (a.length > MAX || b.length > MAX) { T.status($('df-status'), 'Each side can be up to 2 million characters.', 'error'); return; }
    var opts = { ws: $('df-ws').checked, ic: $('df-case').checked }, A, B;
    opts.cmp = comparator(opts);
    try { A = prep(a, 'Original'); B = prep(b, 'Changed'); } catch (e) { T.status($('df-status'), e.message, 'error'); out.innerHTML = ''; return; }
    A = A.replace(/\r\n?/g, '\n'); B = B.replace(/\r\n?/g, '\n');
    var eol = A !== '' && B !== '' && (/\n$/.test(A) !== /\n$/.test(B));
    var list = rows(A, B, opts), add = 0, del = 0;
    list.forEach(function (r) { if (r.t === 'add' || r.t === 'mod') { add++; } if (r.t === 'del' || r.t === 'mod') { del++; } });
    if (!add && !del) {
      out.innerHTML = '<p class="df-empty df-same">No differences' + (opts.ws || opts.ic ? ' (with the options above)' : '') +
        (eol ? ', except that only one text ends with a line break' : '') + '.</p>';
      $('df-stats').textContent = '';
      return;
    }
    $('df-stats').innerHTML = '<span class="df-plus">+' + add + '</span> <span class="df-minus">−' + del + '</span> lines';
    out.innerHTML = render(list, $('df-view').value, opts);
    lastPatch = D.createTwoFilesPatch('original', 'changed', A, B, '', '', { context: CONTEXT, comparator: opts.cmp });
    if (eol) { T.status($('df-status'), 'Only one of the texts ends with a line break. That isn’t shown as a change above.'); }
    $('df-patch').disabled = $('df-copy').disabled = false;
  }
  var later = T.debounce(run, 250);
  ['df-a', 'df-b'].forEach(function (id) { $(id).addEventListener('input', later); });
  ['df-mode', 'df-view', 'df-ws', 'df-case'].forEach(function (id) { $(id).addEventListener('change', run); });
  $('df-out').addEventListener('click', function (e) {
    if (e.target.className !== 'df-more') { return; }
    var fold = e.target.parentNode.parentNode.parentNode;
    fold.nextSibling.hidden = false; fold.parentNode.removeChild(fold);
  });
  $('df-swap').addEventListener('click', function () { var t = $('df-a').value; $('df-a').value = $('df-b').value; $('df-b').value = t; run(); });
  Array.prototype.forEach.call(document.querySelectorAll('[data-df-clear]'), function (b) {
    b.addEventListener('click', function () { $(b.getAttribute('data-df-clear')).value = ''; run(); });
  });
  [['df-fa', 'df-a'], ['df-fb', 'df-b']].forEach(function (p) {
    $(p[0]).addEventListener('change', function () {
      var f = this.files[0]; if (!f) { return; }
      if (f.size > MAX) { T.status($('df-status'), f.name + ' is too large (up to about 2 MB of text).', 'error'); return; }
      T.readFile(f).then(function (txt) { $(p[1]).value = txt; run(); });
      this.value = '';
    });
  });
  $('df-patch').addEventListener('click', function () { if (lastPatch) { T.download('changes.patch', lastPatch, 'text/x-diff'); } });
  $('df-copy').addEventListener('click', function () { if (lastPatch) { T.copy(lastPatch, this); } });
  $('df-sample').addEventListener('click', function () {
    if ($('df-mode').value === 'json') {
      $('df-a').value = '{"name":"Shop app","version":"1.4.0","platforms":["android","ios"],"checkout":{"currency":"USD","guest":true}}';
      $('df-b').value = '{\n  "version": "1.5.0",\n  "name": "Shop app",\n  "platforms": ["android", "ios", "web"],\n  "checkout": {"guest": true, "currency": "EUR"}\n}';
    } else {
      $('df-a').value = 'The basket keeps items for 7 days.\nCheckout asks for an email address.\nThe home page loads 20 products.\nPrices include VAT.\n';
      $('df-b').value = 'The basket keeps items for 7 days.\nCheckout lets guests continue without an account.\nThe home page loads 12 products at a time.\nPrices include VAT.\nDelivery dates are shown before payment.\n';
    }
    run();
  });
}());
