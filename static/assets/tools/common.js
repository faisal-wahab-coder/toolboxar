/* Shared helpers for the Toolboxar developer tools (originally built for www.faisalwahab.com/tools/).
   Everything runs in the browser; nothing a visitor types is sent anywhere. */
(function () {
  'use strict';
  var T = window.FWTools = {};

  T.$ = function (id) { return document.getElementById(id); };
  T.esc = function (s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  };
  T.debounce = function (fn, ms) {
    var t;
    return function () {
      var a = arguments, self = this;
      clearTimeout(t);
      t = setTimeout(function () { fn.apply(self, a); }, ms || 150);
    };
  };

  // Copy text, with a fallback for browsers without the async clipboard API.
  T.copy = function (text, btn) {
    function done(ok) {
      if (!btn) { return; }
      var label = btn.getAttribute('data-label') || btn.textContent;
      btn.setAttribute('data-label', label);
      btn.textContent = ok ? 'Copied' : 'Press Ctrl+C';
      setTimeout(function () { btn.textContent = label; }, 1500);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      return;
    }
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'absolute'; ta.style.left = '-9999px';
    document.body.appendChild(ta); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    done(ok);
  };

  T.download = function (name, data, type) {
    var blob = data instanceof Blob ? data : new Blob([data], { type: type || 'text/plain;charset=utf-8' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  };

  T.readFile = function (file, as) {
    return new Promise(function (resolve, reject) {
      var r = new FileReader();
      r.onload = function () { resolve(r.result); };
      r.onerror = function () { reject(r.error); };
      if (as === 'buffer') { r.readAsArrayBuffer(file); }
      else if (as === 'dataurl') { r.readAsDataURL(file); }
      else { r.readAsText(file); }
    });
  };

  // Options (never user content) kept in the URL so a setup can be shared.
  T.getParams = function () {
    var out = {};
    location.search.replace(/^\?/, '').split('&').forEach(function (kv) {
      if (!kv) { return; }
      var p = kv.split('=');
      out[decodeURIComponent(p[0])] = decodeURIComponent((p[1] || '').replace(/\+/g, ' '));
    });
    return out;
  };
  T.setParams = function (obj) {
    if (!window.history || !history.replaceState) { return; }
    var q = [];
    Object.keys(obj).forEach(function (k) {
      if (obj[k] !== '' && obj[k] !== null && obj[k] !== undefined && obj[k] !== false) {
        q.push(encodeURIComponent(k) + '=' + encodeURIComponent(obj[k]));
      }
    });
    history.replaceState(null, '', location.pathname + (q.length ? '?' + q.join('&') : '') + location.hash);
  };

  T.utf8 = {
    encode: function (s) { return new TextEncoder().encode(s); },
    decode: function (b) { return new TextDecoder('utf-8', { fatal: true }).decode(b); }
  };
  T.bytesToHex = function (bytes) {
    var out = '';
    for (var i = 0; i < bytes.length; i++) { out += (bytes[i] < 16 ? '0' : '') + bytes[i].toString(16); }
    return out;
  };
  T.bytesToBase64 = function (bytes) {
    var s = '';
    for (var i = 0; i < bytes.length; i += 0x8000) { s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); }
    return btoa(s);
  };
  T.base64ToBytes = function (b64) {
    var s = atob(b64), out = new Uint8Array(s.length);
    for (var i = 0; i < s.length; i++) { out[i] = s.charCodeAt(i); }
    return out;
  };
  T.formatBytes = function (n) {
    if (n < 1024) { return n + ' B'; }
    if (n < 1048576) { return (n / 1024).toFixed(1) + ' KB'; }
    return (n / 1048576).toFixed(2) + ' MB';
  };

  // Show a status line under an editor: kind = 'ok' | 'error' | '' (neutral)
  T.status = function (el, text, kind) {
    if (!el) { return; }
    el.textContent = text || '';
    el.className = 'gt-status' + (kind ? ' gt-status-' + kind : '');
    el.hidden = !text;
  };

  // Generic wiring: [data-copy="#id"] copies that element's value/text; [data-copy-text] copies its own text.
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('[data-copy],[data-copy-text]') : null;
    if (!b) { return; }
    var text = b.getAttribute('data-copy-text');
    if (text === null) {
      var el = document.querySelector(b.getAttribute('data-copy'));
      if (!el) { return; }
      text = 'value' in el && el.tagName !== 'PRE' && el.tagName !== 'CODE' && el.tagName !== 'DIV' ? el.value : el.textContent;
    }
    e.preventDefault();
    T.copy(text, b);
  });

  // Reference tables (HTTP status codes, Git commands): search and group filter
  var ref = document.getElementById('ref');
  if (ref) {
    var q = document.getElementById('ref-q'), count = document.getElementById('ref-count');
    var empty = document.getElementById('ref-empty');
    var rows = ref.querySelectorAll('tr[data-search]'), groups = ref.querySelectorAll('.ref-group');
    var chips = ref.querySelectorAll('.td-chip'), group = 'all';
    var params = T.getParams();
    if (params.q) { q.value = params.q; }
    if (params.group && ref.querySelector('.td-chip[data-group="' + params.group.replace(/[^a-z0-9-]/g, '') + '"]')) { group = params.group; }
    var apply = function () {
      var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), shown = 0, i;
      for (i = 0; i < rows.length; i++) {
        var r = rows[i], g = r.closest('.ref-group').getAttribute('data-group');
        var hay = r.getAttribute('data-search');
        var ok = (group === 'all' || g === group) && words.every(function (w) { return hay.indexOf(w) !== -1; });
        r.hidden = !ok; if (ok) { shown++; }
      }
      for (i = 0; i < groups.length; i++) {
        groups[i].hidden = !groups[i].querySelector('tr[data-search]:not([hidden])');
      }
      for (i = 0; i < chips.length; i++) {
        chips[i].setAttribute('aria-pressed', chips[i].getAttribute('data-group') === group ? 'true' : 'false');
      }
      count.textContent = shown === rows.length ? rows.length + ' entries' : shown + ' of ' + rows.length + ' entries';
      empty.hidden = shown !== 0;
      T.setParams({ q: q.value.trim(), group: group === 'all' ? '' : group });
    };
    q.addEventListener('input', apply);
    for (var c = 0; c < chips.length; c++) {
      chips[c].addEventListener('click', function () { group = this.getAttribute('data-group'); apply(); });
    }
    apply();
  }

  // Remember this tool for "Recently used" on /tools/ (localStorage only, last 4, newest first)
  var me = document.querySelector('meta[name="fw-tool"]');
  if (me && /^\/tools\/[a-z0-9-]+\/[a-z0-9-]+\/$/.test(location.pathname)) {
    try {
      var KEY = 'fw-tools-recent', r = JSON.parse(localStorage.getItem(KEY) || '[]');
      if (!Array.isArray(r)) { r = []; }
      r = r.filter(function (x) { return x && x.u !== location.pathname; });
      r.unshift({ n: me.getAttribute('content'), u: location.pathname });
      localStorage.setItem(KEY, JSON.stringify(r.slice(0, 4)));
    } catch (e) { /* storage blocked: nothing to remember */ }
  }
}());
