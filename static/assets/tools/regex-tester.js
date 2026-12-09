/* Regex tester: matching runs in a Web Worker with a 2-second limit */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, worker = null, timer = null, seq = 0;
  var WORKER_URL = (document.currentScript && document.currentScript.src.replace(/regex-tester\.js.*$/, 'regex-worker.js')) || '/assets/tools/regex-worker.js';
  function syncChecks() {
    var f = $('rx-flags').value;
    Array.prototype.forEach.call(document.querySelectorAll('#rx [data-flag]'), function (c) { c.checked = f.indexOf(c.getAttribute('data-flag')) !== -1; });
  }
  function render(res) {
    var st = $('rx-status'), text = $('rx-text').value;
    if (res.error) { T.status(st, res.error, 'error'); $('rx-hl').textContent = text; $('rx-groups').tBodies[0].innerHTML = ''; $('rx-out').textContent = ''; return; }
    var ms = res.matches;
    T.status(st, ms.length ? ms.length + (ms.length === 1 ? ' match' : ' matches') + (ms.length >= 5000 ? ' (stopped at 5,000)' : '') : 'No match', ms.length ? 'ok' : '');
    var html = '', pos = 0;
    ms.forEach(function (m) {
      if (m.index < pos) { return; }
      html += T.esc(text.slice(pos, m.index)) + '<mark class="gt-hl">' + (m.text ? T.esc(m.text) : '&#8203;') + '</mark>';
      pos = m.index + m.text.length;
    });
    $('rx-hl').innerHTML = html + T.esc(text.slice(pos));
    $('rx-groups').tBodies[0].innerHTML = ms.slice(0, 50).map(function (m, i) {
      var g = m.groups.map(function (v, j) { return '<code>$' + (j + 1) + '</code> ' + (v === undefined ? '<i>unmatched</i>' : '<code>' + T.esc(v) + '</code>'); });
      if (m.named) { g = Object.keys(m.named).map(function (k) { return '<code>' + T.esc(k) + '</code> = <code>' + T.esc(m.named[k] === undefined ? '' : m.named[k]) + '</code>'; }); }
      return '<tr><th scope="row">#' + (i + 1) + ' at ' + m.index + '</th><td><code>' + T.esc(m.text) + '</code>' + (g.length ? '<br>' + g.join(' · ') : '') + '</td></tr>';
    }).join('') + (ms.length > 50 ? '<tr><td colspan="2">… and ' + (ms.length - 50) + ' more</td></tr>' : '');
    $('rx-out').textContent = res.replaced === null ? '' : res.replaced;
  }
  function run() {
    var pat = $('rx-pat').value, flags = $('rx-flags').value.replace(/[^dgimsuyv]/g, '');
    $('rx-js').textContent = 'const re = /' + pat.replace(/\//g, '\\/') + '/' + flags + ';\n' +
      (flags.indexOf('g') !== -1 ? 'const matches = [...text.matchAll(re)];\nconst result = text.replace(re, ' + JSON.stringify($('rx-rep').value) + ');' : 'const match = text.match(re);\nconst result = text.replace(re, ' + JSON.stringify($('rx-rep').value) + ');');
    if (!pat) { T.status($('rx-status'), ''); $('rx-hl').textContent = $('rx-text').value; $('rx-groups').tBodies[0].innerHTML = ''; $('rx-out').textContent = ''; return; }
    if (!worker) { worker = new Worker(WORKER_URL); }
    var id = ++seq;
    clearTimeout(timer);
    worker.onmessage = function (e) { if (id === seq) { clearTimeout(timer); render(e.data); } };
    timer = setTimeout(function () {
      worker.terminate(); worker = null;
      T.status($('rx-status'), 'Stopped after 2 seconds: this pattern backtracks too much on this text (catastrophic backtracking). Make quantifiers more specific or avoid nested ones like (a+)+.', 'error');
    }, 2000);
    worker.postMessage({ pattern: pat, flags: flags, text: $('rx-text').value, replace: $('rx-rep').value });
  }
  var later = T.debounce(run, 150);
  ['rx-pat', 'rx-text', 'rx-rep'].forEach(function (id) { $(id).addEventListener('input', later); });
  $('rx-flags').addEventListener('input', function () { syncChecks(); later(); });
  Array.prototype.forEach.call(document.querySelectorAll('#rx [data-flag]'), function (c) {
    c.addEventListener('change', function () {
      var f = $('rx-flags').value.replace(new RegExp(c.getAttribute('data-flag'), 'g'), '');
      $('rx-flags').value = (c.checked ? f + c.getAttribute('data-flag') : f).split('').sort().join('');
      run();
    });
  });
  (function () { // ?p=pattern&f=flags&t=text, used by the regex pattern library's "Open in the regex tester" links
    var q = T.getParams();
    if (q.p) { $('rx-pat').value = q.p; $('rx-flags').value = (q.f || '').replace(/[^dgimsuyv]/g, ''); if (q.t) { $('rx-text').value = q.t; } }
  }());
  syncChecks(); run();
}());
