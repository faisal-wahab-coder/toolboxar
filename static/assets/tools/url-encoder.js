/* URL encoder/decoder and parser */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, mode = 'enc';
  function run() {
    var v = $('ue-in').value, plus = $('ue-plus').checked, st = $('ue-status');
    if (!v) { $('ue-out').value = ''; T.status(st, ''); return; }
    if (mode === 'enc') {
      var e = $('ue-scope').value === 'uri' ? encodeURI(v) : encodeURIComponent(v);
      $('ue-out').value = plus ? e.replace(/%20/g, '+') : e; T.status(st, '');
    } else {
      try { $('ue-out').value = decodeURIComponent(plus ? v.replace(/\+/g, ' ') : v); T.status(st, ''); }
      catch (err) { $('ue-out').value = ''; T.status(st, 'Can\'t decode: there is a % that isn\'t followed by two hex digits, or the bytes aren\'t valid UTF-8.', 'error'); }
    }
  }
  function parse() {
    var box = $('ue-parts'), raw = $('ue-url').value.trim();
    if (!raw) { box.hidden = true; return; }
    var u;
    try { u = new URL(raw); } catch (e) { box.hidden = false; box.innerHTML = '<p class="gt-status gt-status-error">Not a complete URL. Include the scheme, for example https://</p>'; return; }
    var rows = [['Scheme', u.protocol.replace(/:$/, '')], ['Username', u.username], ['Password', u.password ? '••••' : ''], ['Host', u.hostname], ['Port', u.port || '(default)'], ['Path', decodeSafe(u.pathname)], ['Query', u.search], ['Fragment', decodeSafe(u.hash.replace(/^#/, ''))], ['Origin', u.origin]]
      .filter(function (r) { return r[1]; });
    var html = '<table class="gt-kv"><tbody>' + rows.map(function (r) { return '<tr><th scope="row">' + r[0] + '</th><td><code>' + T.esc(r[1]) + '</code></td></tr>'; }).join('') + '</tbody></table>';
    var params = [];
    u.searchParams.forEach(function (val, key) { params.push('<tr><th scope="row"><code>' + T.esc(key) + '</code></th><td>' + T.esc(val) + '</td></tr>'); });
    if (params.length) { html += '<h4 class="fs-h6 mt-3">Query parameters (decoded)</h4><table class="gt-kv"><tbody>' + params.join('') + '</tbody></table>'; }
    box.innerHTML = html; box.hidden = false;
  }
  function decodeSafe(s) { try { return decodeURIComponent(s); } catch (e) { return s; } }
  document.querySelector('#ue .gt-tabs').addEventListener('click', function (e) {
    var b = e.target.closest('.gt-tab'); if (!b || b.getAttribute('data-mode') === mode) { return; }
    mode = b.getAttribute('data-mode');
    var tabs = document.querySelectorAll('#ue .gt-tab');
    for (var i = 0; i < tabs.length; i++) { tabs[i].setAttribute('aria-pressed', tabs[i] === b ? 'true' : 'false'); }
    $('ue-in-label').textContent = mode === 'enc' ? 'Text' : 'Encoded';
    $('ue-out-label').textContent = mode === 'enc' ? 'Encoded' : 'Decoded';
    $('ue-scope-f').hidden = mode === 'dec';
    $('ue-in').value = $('ue-out').value; run();
  });
  ['ue-in', 'ue-scope', 'ue-plus'].forEach(function (id) { $(id).addEventListener('input', run); $(id).addEventListener('change', run); });
  $('ue-url').addEventListener('input', parse);
}());
