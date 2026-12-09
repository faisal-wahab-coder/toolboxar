/* .gitignore generator from GitHub's gitignore templates (CC0-1.0, data/gitignore.json). */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc, D = null, picked = [], hit = -1;
  function find(name) { var n = name.toLowerCase(); return D.templates.filter(function (t) { return t.name.toLowerCase() === n; })[0]; }
  function search(q) {
    q = q.trim().toLowerCase(); if (!q) { return []; }
    return D.templates.map(function (t) {
      var n = t.name.toLowerCase(), s = n === q ? 3 : n.indexOf(q) === 0 ? 2 : n.indexOf(q) >= 0 ? 1 : 0;
      return { t: t, s: s };
    }).filter(function (x) { return x.s && picked.indexOf(x.t) < 0; }).sort(function (a, b) { return b.s - a.s || a.t.name.length - b.t.name.length; }).slice(0, 12).map(function (x) { return x.t; });
  }
  function showResults() {
    var r = search($('gi-q').value); hit = r.length ? 0 : -1;
    $('gi-res').innerHTML = r.map(function (t, i) {
      return '<li role="option" id="gi-o' + i + '" class="gi-opt' + (i === 0 ? ' is-on' : '') + '" data-path="' + esc(t.path) + '" aria-selected="' + (i === 0) + '">' + esc(t.name) + ' <span>' + esc(t.group) + '</span></li>';
    }).join('');
    $('gi-q').setAttribute('aria-activedescendant', r.length ? 'gi-o0' : '');
  }
  function add(t) { if (t && picked.indexOf(t) < 0) { picked.push(t); } $('gi-q').value = ''; $('gi-res').innerHTML = ''; build(); }
  function build() {
    $('gi-chips').innerHTML = picked.map(function (t, i) { return '<button type="button" class="td-chip gi-chip" data-i="' + i + '" aria-label="Remove ' + esc(t.name) + '">' + esc(t.name) + ' ×</button>'; }).join('');
    var seen = {}, out = [], dupes = 0, dedupe = $('gi-dedupe').checked;
    picked.forEach(function (t) {
      out.push('### ' + t.name + ' (' + t.path + ')');
      t.text.replace(/\r\n?/g, '\n').split('\n').forEach(function (l) {
        var k = l.trim();
        if (dedupe && k && k.charAt(0) !== '#' && seen[k]) { dupes++; return; }
        if (k && k.charAt(0) !== '#') { seen[k] = true; }
        out.push(l);
      });
      out.push('');
    });
    var extra = $('gi-extra').value.trim();
    if (extra) { out.push('### Your own rules', extra, ''); }
    $('gi-out').value = picked.length || extra ? '# Generated with https://toolboxar.com/gitignore-generator/\n# Templates from github/gitignore (CC0-1.0)\n\n' + out.join('\n').replace(/\n{3,}/g, '\n\n') : '';
    $('gi-src').textContent = picked.length ? picked.length + ' template' + (picked.length === 1 ? '' : 's') + (dupes ? ', ' + dupes + ' repeated line' + (dupes === 1 ? '' : 's') + ' removed' : '') + '. Templates from github/gitignore, updated ' + D.date + '.' : '';
    T.setParams({ t: picked.map(function (t) { return t.name; }).join(',') || null });
  }
  $('gi-q').addEventListener('input', showResults);
  $('gi-q').addEventListener('keydown', function (e) {
    var opts = $('gi-res').querySelectorAll('.gi-opt');
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      if (!opts.length) { return; } e.preventDefault();
      hit = (hit + (e.key === 'ArrowDown' ? 1 : -1) + opts.length) % opts.length;
      Array.prototype.forEach.call(opts, function (o, i) { o.className = 'gi-opt' + (i === hit ? ' is-on' : ''); o.setAttribute('aria-selected', i === hit ? 'true' : 'false'); });
      $('gi-q').setAttribute('aria-activedescendant', 'gi-o' + hit);
    } else if (e.key === 'Enter') {
      e.preventDefault(); if (hit >= 0 && opts[hit]) { add(D.templates.filter(function (t) { return t.path === opts[hit].getAttribute('data-path'); })[0]); }
    } else if (e.key === 'Escape') { $('gi-res').innerHTML = ''; }
  });
  $('gi-res').addEventListener('mousedown', function (e) {
    var li = e.target.closest('.gi-opt'); if (!li) { return; } e.preventDefault();
    add(D.templates.filter(function (t) { return t.path === li.getAttribute('data-path'); })[0]); $('gi-q').focus();
  });
  $('gi-chips').addEventListener('click', function (e) { var b = e.target.closest('.gi-chip'); if (b) { picked.splice(+b.getAttribute('data-i'), 1); build(); } });
  Array.prototype.forEach.call(document.querySelectorAll('.gi-q'), function (b) {
    b.addEventListener('click', function () { b.getAttribute('data-gi').split(',').forEach(function (n) { var t = find(n); if (t && picked.indexOf(t) < 0) { picked.push(t); } }); build(); });
  });
  $('gi-extra').addEventListener('input', T.debounce(build, 200));
  $('gi-dedupe').addEventListener('change', build);
  $('gi-copy').addEventListener('click', function () { if ($('gi-out').value) { T.copy($('gi-out').value, this); } });
  $('gi-dl').addEventListener('click', function () { if ($('gi-out').value) { T.download('.gitignore', $('gi-out').value, 'text/plain'); } });
  $('gi-q').disabled = true; $('gi-q').placeholder = 'Loading templates…';
  fetch('/assets/tools/data/gitignore.json').then(function (r) { return r.json(); }).then(function (d) {
    D = d; $('gi-q').disabled = false; $('gi-q').placeholder = 'Type to search ' + d.templates.length + ' templates: Node, Android, Swift, Flutter, macOS…';
    var q = T.getParams().t; if (q) { q.split(',').forEach(function (n) { var t = find(n); if (t) { picked.push(t); } }); }
    build();
  }).catch(function () { $('gi-q').placeholder = 'The templates could not load. Reload the page.'; });
}());
