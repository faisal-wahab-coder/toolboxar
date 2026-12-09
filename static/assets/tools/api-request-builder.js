/* API request builder: form -> request model -> code (http-codegen.js) */
(function () {
  'use strict';
  var T = window.FWTools, H = window.FWHttp, $ = T.$, lang = 'curl';
  function pairRow(box, k, v) {
    var row = document.createElement('div'); row.className = 'gt-pair';
    row.innerHTML = '<input class="form-control gt-kbd" placeholder="Name" aria-label="Name" spellcheck="false"><input class="form-control gt-kbd" placeholder="Value" aria-label="Value" spellcheck="false"><button type="button" class="gt-x" aria-label="Remove">×</button>';
    row.children[0].value = k || ''; row.children[1].value = v || '';
    box.appendChild(row);
  }
  function pairs(id) {
    return Array.prototype.map.call($(id).querySelectorAll('.gt-pair'), function (r) { return [r.children[0].value.trim(), r.children[1].value]; })
      .filter(function (p) { return p[0]; });
  }
  function build() {
    var st = $('ab-status'); T.status(st, '');
    var url = $('ab-url').value.trim(), u;
    try { u = new URL(url); } catch (e) { T.status(st, 'Enter a full URL including https://', 'error'); return null; }
    pairs('ab-query').forEach(function (p) { u.searchParams.append(p[0], p[1]); });
    var headers = pairs('ab-headers'), auth = $('ab-auth').value, a1 = $('ab-auth-1').value, a2 = $('ab-auth-2').value;
    if (auth === 'bearer' && a1) { headers.push(['Authorization', 'Bearer ' + a1]); }
    if (auth === 'basic' && (a1 || a2)) { headers.push(['Authorization', 'Basic ' + T.bytesToBase64(T.utf8.encode(a1 + ':' + a2))]); }
    if (auth === 'apikey' && a1) { headers.push([a1, a2]); }
    var bt = $('ab-btype').value, body = null, method = $('ab-method').value;
    if (bt !== 'none' && method !== 'GET' && method !== 'HEAD') {
      body = $('ab-body').value;
      var hasCt = H.header({ headers: headers }, 'content-type');
      if (bt === 'json') {
        try { body = JSON.stringify(JSON.parse(body || '{}')); } catch (e) { T.status(st, 'The JSON body isn\'t valid: ' + e.message, 'error'); }
        if (!hasCt) { headers.push(['Content-Type', 'application/json']); }
      }
      if (bt === 'form') {
        var sp = new URLSearchParams();
        body.split(/\n/).forEach(function (line) { var i = line.indexOf('='); if (line.trim()) { sp.append(i < 0 ? line.trim() : line.slice(0, i).trim(), i < 0 ? '' : line.slice(i + 1)); } });
        body = sp.toString();
        if (!hasCt) { headers.push(['Content-Type', 'application/x-www-form-urlencoded']); }
      }
    }
    return { method: method, url: u.toString(), headers: headers, body: body, form: null };
  }
  function render() {
    var bt = $('ab-btype').value, auth = $('ab-auth').value, m = $('ab-method').value;
    $('ab-body-f').hidden = bt === 'none';
    $('ab-body').placeholder = bt === 'form' ? 'one field per line:\nname=value' : bt === 'json' ? '{"name": "value"}' : '';
    $('ab-body-row').hidden = m === 'GET' || m === 'HEAD';
    $('ab-auth-a').hidden = auth === 'none';
    $('ab-auth-b').hidden = auth === 'none' || auth === 'bearer';
    $('ab-auth-1-label').textContent = auth === 'basic' ? 'Username' : auth === 'apikey' ? 'Header name' : 'Token';
    $('ab-auth-2-label').textContent = auth === 'apikey' ? 'Key' : 'Password';
    var r = build();
    $('ab-code').textContent = r ? H.generate(r, lang) : '';
  }
  var tabs = $('ab-langs');
  H.LANGS.forEach(function (l) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'gt-tab'; b.setAttribute('role', 'tab');
    b.setAttribute('aria-selected', l[0] === lang ? 'true' : 'false'); b.setAttribute('data-lang', l[0]); b.textContent = l[1];
    tabs.appendChild(b);
  });
  tabs.addEventListener('click', function (e) {
    var b = e.target.closest('.gt-tab'); if (!b) { return; }
    lang = b.getAttribute('data-lang');
    Array.prototype.forEach.call(tabs.children, function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
    $('ab-lang-label').textContent = b.textContent; render(); T.setParams({ lang: lang === 'curl' ? '' : lang });
  });
  $('ab').addEventListener('click', function (e) {
    var add = e.target.closest('[data-add]'); if (add) { pairRow($(add.getAttribute('data-add'))); render(); return; }
    var x = e.target.closest('.gt-x'); if (x) { x.parentNode.remove(); render(); }
  });
  $('ab').addEventListener('input', render);
  $('ab').addEventListener('change', render);
  pairRow($('ab-query'), 'page', '1');
  pairRow($('ab-headers'), 'Accept', 'application/json');
  var p = T.getParams();
  if (p.lang) { var t = tabs.querySelector('[data-lang="' + p.lang.replace(/[^a-z]/g, '') + '"]'); if (t) { t.click(); } }
  render();
}());
