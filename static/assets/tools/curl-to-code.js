/* cURL -> request model -> code. Tokeniser handles '...', "...", $'...' and backslash line continuations. */
(function () {
  'use strict';
  var T = window.FWTools, H = window.FWHttp, $ = T.$, lang = 'fetch';
  function tokens(s) {
    var out = [], cur = null, i = 0, c;
    s = s.replace(/\\\r?\n/g, ' ').replace(/\^\r?\n/g, ' '); // bash and cmd.exe line continuations
    function push() { if (cur !== null) { out.push(cur); cur = null; } }
    while (i < s.length) {
      c = s[i];
      if (/\s/.test(c)) { push(); i++; continue; }
      if (cur === null) { cur = ''; }
      if (c === "'") { var j = s.indexOf("'", i + 1); if (j < 0) { throw new Error('Unclosed single quote'); } cur += s.slice(i + 1, j); i = j + 1; continue; }
      if (c === '$' && s[i + 1] === "'") {
        i += 2;
        while (i < s.length && s[i] !== "'") {
          if (s[i] === '\\') {
            var n = s[i + 1], map = { n: '\n', t: '\t', r: '\r', '\\': '\\', "'": "'", '"': '"', '0': '\0', e: '\x1b' };
            if (map[n] !== undefined) { cur += map[n]; i += 2; }
            else if (n === 'x') { cur += String.fromCharCode(parseInt(s.substr(i + 2, 2), 16)); i += 4; }
            else if (n === 'u') { cur += String.fromCharCode(parseInt(s.substr(i + 2, 4), 16)); i += 6; }
            else { cur += n; i += 2; }
          } else { cur += s[i++]; }
        }
        i++; continue;
      }
      if (c === '"') {
        i++;
        while (i < s.length && s[i] !== '"') { if (s[i] === '\\' && /["\\$`]/.test(s[i + 1])) { cur += s[i + 1]; i += 2; } else { cur += s[i++]; } }
        if (i >= s.length) { throw new Error('Unclosed double quote'); }
        i++; continue;
      }
      if (c === '\\' && i + 1 < s.length) { cur += s[i + 1]; i += 2; continue; }
      cur += c; i++;
    }
    push();
    return out;
  }
  var WITH_VALUE = { '-X': 'method', '--request': 'method', '-H': 'header', '--header': 'header', '-d': 'data', '--data': 'data', '--data-ascii': 'data', '--data-raw': 'raw', '--data-binary': 'data', '--data-urlencode': 'urlenc', '--json': 'json', '-F': 'form', '--form': 'form', '--form-string': 'formstr', '-u': 'user', '--user': 'user', '-b': 'cookie', '--cookie': 'cookie', '-A': 'agent', '--user-agent': 'agent', '-e': 'referer', '--referer': 'referer', '--url': 'url', '-o': 'skip', '--output': 'skip', '-m': 'skip', '--max-time': 'skip', '--connect-timeout': 'skip', '--retry': 'skip', '-x': 'skip', '--proxy': 'skip', '-w': 'skip', '--write-out': 'skip', '--cacert': 'skip', '--cert': 'skip', '--key': 'skip', '-T': 'skip', '--upload-file': 'skip' };
  var FLAGS = { '-G': 'get', '--get': 'get', '-I': 'head', '--head': 'head', '-L': 'ign', '--location': 'ign', '-s': 'ign', '--silent': 'ign', '-S': 'ign', '--show-error': 'ign', '-k': 'insecure', '--insecure': 'insecure', '--compressed': 'ign', '-v': 'ign', '--verbose': 'ign', '-i': 'ign', '--include': 'ign', '-f': 'ign', '--fail': 'ign', '--http1.1': 'ign', '--http2': 'ign', '-#': 'ign', '--progress-bar': 'ign', '-N': 'ign', '--no-buffer': 'ign' };
  function parse(cmd) {
    var t = tokens(cmd.trim());
    if (!t.length || !/^curl(\.exe)?$/i.test(t[0])) { throw new Error('The command should start with curl'); }
    var r = { method: null, url: null, headers: [], data: [], form: [], user: null, get: false, notes: [] };
    for (var i = 1; i < t.length; i++) {
      var a = t[i], val = null, kind;
      var eq = /^(--[a-z0-9-]+)=(.*)$/.exec(a);
      if (eq && WITH_VALUE[eq[1]]) { a = eq[1]; val = eq[2]; }
      if (WITH_VALUE[a]) { kind = WITH_VALUE[a]; if (val === null) { val = t[++i]; } if (val === undefined) { throw new Error(a + ' needs a value'); } }
      else if (/^-[A-Za-z]{2,}$/.test(a) && !FLAGS[a]) { // combined short flags like -sSL or -XPOST
        if (WITH_VALUE[a.slice(0, 2)]) { kind = WITH_VALUE[a.slice(0, 2)]; val = a.slice(2); }
        else { a.slice(1).split('').forEach(function (f) { if (FLAGS['-' + f] === 'get') { r.get = true; } else if (FLAGS['-' + f] === 'head') { r.method = 'HEAD'; } }); continue; }
      } else if (FLAGS[a]) {
        if (FLAGS[a] === 'get') { r.get = true; } else if (FLAGS[a] === 'head') { r.method = 'HEAD'; } else if (FLAGS[a] === 'insecure') { r.notes.push('-k (insecure) was ignored: the code keeps certificate checks on.'); }
        continue;
      } else if (/^-/.test(a)) { r.notes.push('Ignored option: ' + a); continue; }
      else { if (!r.url) { r.url = a; } continue; }
      switch (kind) {
        case 'method': r.method = val.toUpperCase(); break;
        case 'header': var c = val.indexOf(':'); if (c > 0) { var v = val.slice(c + 1).trim(); if (v) { r.headers.push([val.slice(0, c).trim(), v]); } } break;
        case 'data': r.data.push(val.charAt(0) === '@' ? (r.notes.push('Data from file ' + val.slice(1) + ' was left as a placeholder.'), '<contents of ' + val.slice(1) + '>') : val); break;
        case 'raw': r.data.push(val); break;
        case 'urlenc': var e = val.indexOf('='); r.data.push(e < 0 ? encodeURIComponent(val) : val.slice(0, e) + '=' + encodeURIComponent(val.slice(e + 1))); break;
        case 'json': r.data.push(val); if (!H.header(r, 'content-type')) { r.headers.push(['Content-Type', 'application/json']); } if (!H.header(r, 'accept')) { r.headers.push(['Accept', 'application/json']); } break;
        case 'form': var f = val.indexOf('='); if (f > 0) { var fv = val.slice(f + 1); r.form.push([val.slice(0, f), fv.replace(/^[@<]/, '').replace(/;type=.*$/, ''), /^@/.test(fv)]); } break;
        case 'formstr': var g = val.indexOf('='); if (g > 0) { r.form.push([val.slice(0, g), val.slice(g + 1), false]); } break;
        case 'user': r.user = val; break;
        case 'cookie': r.headers.push(['Cookie', val]); break;
        case 'agent': r.headers.push(['User-Agent', val]); break;
        case 'referer': r.headers.push(['Referer', val]); break;
        case 'url': r.url = val; break;
      }
    }
    if (!r.url) { throw new Error('No URL found'); }
    if (!/^[a-z]+:\/\//i.test(r.url)) { r.url = 'http://' + r.url; }
    if (r.user !== null) { var p = r.user.indexOf(':'); r.headers.push(['Authorization', 'Basic ' + T.bytesToBase64(T.utf8.encode(p < 0 ? r.user + ':' : r.user))]); if (p < 0) { r.notes.push('-u had no password; cURL would prompt for one.'); } }
    var body = r.data.length ? r.data.join('&') : null;
    if (r.get && body) { r.url += (r.url.indexOf('?') < 0 ? '?' : '&') + body; body = null; }
    if (body !== null && !H.header(r, 'content-type')) { r.headers.push(['Content-Type', 'application/x-www-form-urlencoded']); }
    var method = r.method || (body !== null || r.form.length ? 'POST' : 'GET');
    return { method: method, url: r.url, headers: r.headers, body: body, form: r.form.length ? r.form : null, notes: r.notes };
  }
  function run() {
    var st = $('cc-status'), sum = $('cc-summary'), src = $('cc-in').value;
    if (!src.trim()) { $('cc-code').textContent = ''; sum.hidden = true; T.status(st, ''); return; }
    var r;
    try { r = parse(src); } catch (e) { $('cc-code').textContent = ''; sum.hidden = true; T.status(st, e.message, 'error'); return; }
    T.status(st, r.notes.length ? r.notes.join(' ') : '', r.notes.length ? '' : null);
    sum.innerHTML = '<table class="gt-kv"><tbody><tr><th scope="row">Request</th><td><code>' + T.esc(r.method + ' ' + r.url) + '</code></td></tr>' +
      (r.headers.length ? '<tr><th scope="row">Headers</th><td>' + r.headers.map(function (h) { return '<code>' + T.esc(h[0]) + '</code>'; }).join(', ') + '</td></tr>' : '') +
      (r.body ? '<tr><th scope="row">Body</th><td>' + T.formatBytes(T.utf8.encode(r.body).length) + '</td></tr>' : '') +
      (r.form ? '<tr><th scope="row">Form fields</th><td>' + r.form.length + '</td></tr>' : '') + '</tbody></table>';
    sum.hidden = false;
    $('cc-code').textContent = H.generate(r, lang);
  }
  var tabs = $('cc-langs');
  H.LANGS.filter(function (l) { return l[0] !== 'curl'; }).forEach(function (l) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'gt-tab'; b.setAttribute('role', 'tab');
    b.setAttribute('aria-selected', l[0] === lang ? 'true' : 'false'); b.setAttribute('data-lang', l[0]); b.textContent = l[1];
    tabs.appendChild(b);
  });
  tabs.addEventListener('click', function (e) {
    var b = e.target.closest('.gt-tab'); if (!b) { return; }
    lang = b.getAttribute('data-lang');
    Array.prototype.forEach.call(tabs.children, function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
    $('cc-lang-label').textContent = b.textContent; run(); T.setParams({ lang: lang === 'fetch' ? '' : lang });
  });
  $('cc-in').addEventListener('input', T.debounce(run, 200));
  $('cc-sample').addEventListener('click', function () {
    $('cc-in').value = "curl 'https://api.example.com/v1/orders' \\\n  -H 'Authorization: Bearer YOUR_TOKEN' \\\n  -H 'Content-Type: application/json' \\\n  -H 'Accept: application/json' \\\n  --data-raw '{\"productId\":101,\"quantity\":2,\"currency\":\"USD\"}' \\\n  --compressed";
    run();
  });
  var p = T.getParams();
  if (p.lang) { var t = tabs.querySelector('[data-lang="' + p.lang.replace(/[^a-z]/g, '') + '"]'); if (t) { t.click(); } }
}());
