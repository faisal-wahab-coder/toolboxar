/* Hash generator: SHA-1/2 and HMAC via Web Crypto; MD5 (and HMAC-MD5) implemented here. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var fileBytes = null, fileName = '', last = {};

  // ---- MD5 (RFC 1321) over a Uint8Array ----
  function md5(bytes) {
    var K = new Int32Array(64), S = [7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21];
    for (var i = 0; i < 64; i++) { K[i] = Math.floor(Math.abs(Math.sin(i + 1)) * 4294967296) | 0; }
    var n = bytes.length, padded = new Uint8Array(((n + 8 >> 6) + 1) << 6);
    padded.set(bytes); padded[n] = 0x80;
    var bits = n * 8, dv = new DataView(padded.buffer);
    dv.setUint32(padded.length - 8, bits >>> 0, true);
    dv.setUint32(padded.length - 4, Math.floor(bits / 4294967296), true);
    var a0 = 0x67452301, b0 = 0xefcdab89 | 0, c0 = 0x98badcfe | 0, d0 = 0x10325476;
    var M = new Int32Array(16);
    for (var off = 0; off < padded.length; off += 64) {
      for (i = 0; i < 16; i++) { M[i] = dv.getInt32(off + i * 4, true); }
      var A = a0, B = b0, C = c0, D = d0, F, g;
      for (i = 0; i < 64; i++) {
        if (i < 16) { F = (B & C) | (~B & D); g = i; }
        else if (i < 32) { F = (D & B) | (~D & C); g = (5 * i + 1) % 16; }
        else if (i < 48) { F = B ^ C ^ D; g = (3 * i + 5) % 16; }
        else { F = C ^ (B | ~D); g = (7 * i) % 16; }
        F = (F + A + K[i] + M[g]) | 0;
        A = D; D = C; C = B;
        B = (B + ((F << S[i]) | (F >>> (32 - S[i])))) | 0;
      }
      a0 = (a0 + A) | 0; b0 = (b0 + B) | 0; c0 = (c0 + C) | 0; d0 = (d0 + D) | 0;
    }
    var out = new Uint8Array(16), ov = new DataView(out.buffer);
    ov.setInt32(0, a0, true); ov.setInt32(4, b0, true); ov.setInt32(8, c0, true); ov.setInt32(12, d0, true);
    return out;
  }
  function concat(a, b) { var c = new Uint8Array(a.length + b.length); c.set(a); c.set(b, a.length); return c; }
  function hmacMd5(key, msg) {
    if (key.length > 64) { key = md5(key); }
    var k = new Uint8Array(64); k.set(key);
    var ipad = k.map(function (x) { return x ^ 0x36; }), opad = k.map(function (x) { return x ^ 0x5c; });
    return md5(concat(opad, md5(concat(ipad, msg))));
  }
  function fmt(bytes) {
    var f = $('hg-fmt').value;
    if (f === 'b64') { return T.bytesToBase64(bytes); }
    var h = T.bytesToHex(bytes); return f === 'HEX' ? h.toUpperCase() : h;
  }
  function data() {
    if (fileBytes) { return fileBytes; }
    var v = $('hg-in').value; if ($('hg-trim').checked) { v = v.trim(); }
    return T.utf8.encode(v);
  }
  var ALGS = [['MD5', null], ['SHA-1', 'SHA-1'], ['SHA-256', 'SHA-256'], ['SHA-384', 'SHA-384'], ['SHA-512', 'SHA-512']];
  function run() {
    var msg = data(), keyText = $('hg-key').value, key = keyText ? T.utf8.encode(keyText) : null;
    var tbody = $('hg-table').tBodies[0];
    if (!fileBytes && !$('hg-in').value) { tbody.innerHTML = ''; T.status($('hg-status'), ''); last = {}; compare(); return; }
    T.status($('hg-status'), (key ? 'HMAC of ' : 'Hash of ') + (fileBytes ? fileName + ' (' + T.formatBytes(msg.length) + ')' : msg.length + ' bytes of UTF-8 text'), '');
    if (!window.crypto || !crypto.subtle) { T.status($('hg-status'), 'SHA hashes need a secure (HTTPS) page.', 'error'); }
    var jobs = ALGS.map(function (a) {
      if (!a[1]) { return Promise.resolve(key ? hmacMd5(key, msg) : md5(msg)); }
      if (!crypto.subtle) { return Promise.resolve(null); }
      if (!key) { return crypto.subtle.digest(a[1], msg).then(function (b) { return new Uint8Array(b); }); }
      return crypto.subtle.importKey('raw', key, { name: 'HMAC', hash: a[1] }, false, ['sign'])
        .then(function (k) { return crypto.subtle.sign('HMAC', k, msg); }).then(function (b) { return new Uint8Array(b); });
    });
    Promise.all(jobs).then(function (res) {
      last = {};
      tbody.innerHTML = ALGS.map(function (a, i) {
        if (!res[i]) { return ''; }
        var v = fmt(res[i]); last[a[0]] = v;
        return '<tr><th scope="row">' + (key ? 'HMAC-' : '') + a[0] + (i < 2 ? ' <span class="ref-tag">legacy</span>' : '') + '</th><td><code>' + T.esc(v) + '</code></td><td><button type="button" class="btn btn-outline-primary btn-sm" data-copy-text="' + T.esc(v) + '">Copy</button></td></tr>';
      }).join('');
      compare();
    });
  }
  function compare() {
    var c = $('hg-cmp').value.trim(), cs = $('hg-cstatus');
    if (!c) { T.status(cs, ''); return; }
    var lc = c.toLowerCase(), hit = Object.keys(last).filter(function (k) { return last[k].toLowerCase() === lc || last[k] === c; });
    T.status(cs, hit.length ? 'Match: ' + hit.join(', ') : 'No match with any of the hashes above', hit.length ? 'ok' : 'error');
  }
  var later = T.debounce(run, 200);
  $('hg-in').addEventListener('input', function () { fileBytes = null; later(); });
  ['hg-fmt', 'hg-trim', 'hg-key'].forEach(function (id) { $(id).addEventListener('input', later); $(id).addEventListener('change', later); });
  $('hg-cmp').addEventListener('input', compare);
  $('hg-file').addEventListener('change', function () {
    var f = this.files[0]; if (!f) { return; }
    if (f.size > 200 * 1048576) { T.status($('hg-status'), 'Files over 200 MB are too large to hash in a browser tab.', 'error'); return; }
    T.readFile(f, 'buffer').then(function (buf) { fileBytes = new Uint8Array(buf); fileName = f.name; $('hg-in').value = ''; $('hg-in').placeholder = 'Hashing ' + f.name + ' (type here to hash text instead)'; run(); });
    this.value = '';
  });
}());
