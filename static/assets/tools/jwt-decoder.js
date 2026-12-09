/* JWT decoder with HS256/384/512 verification via Web Crypto. Nothing is stored or sent. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var input = $('jw-in'), status = $('jw-status'), parts = null, header = null;
  function b64url(s) { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) { s += '='; } return T.base64ToBytes(s); }
  function when(sec) {
    var d = new Date(sec * 1000), diff = Math.round((d - Date.now()) / 1000), a = Math.abs(diff);
    var rel = a < 60 ? a + ' s' : a < 3600 ? Math.round(a / 60) + ' min' : a < 86400 ? Math.round(a / 3600) + ' h' : Math.round(a / 86400) + ' days';
    return d.toLocaleString() + ' (' + (a < 5 ? 'just now' : diff >= 0 ? 'in ' + rel : rel + ' ago') + ')';
  }
  var NAMES = { iss: 'Issuer', sub: 'Subject', aud: 'Audience', exp: 'Expires', nbf: 'Not before', iat: 'Issued at', jti: 'Token ID', scope: 'Scope', azp: 'Authorised party' };
  function run() {
    $('jw-claims').hidden = true; $('jw-head').textContent = ''; $('jw-body').textContent = ''; T.status($('jw-vstatus'), ''); parts = null;
    var tok = input.value.trim().replace(/^Bearer\s+/i, '');
    if (!tok) { T.status(status, ''); return; }
    var p = tok.split('.');
    if (p.length === 5) { T.status(status, 'This looks like an encrypted JWT (JWE, five parts). Its payload can only be read with the decryption key.', 'error'); return; }
    if (p.length !== 3) { T.status(status, 'A JWT has three parts separated by dots; this has ' + p.length + '.', 'error'); return; }
    var body;
    try {
      header = JSON.parse(T.utf8.decode(b64url(p[0])));
      body = JSON.parse(T.utf8.decode(b64url(p[1])));
    } catch (e) { T.status(status, 'Could not decode: the header or payload is not Base64URL-encoded JSON.', 'error'); return; }
    parts = p;
    $('jw-head').textContent = JSON.stringify(header, null, 2);
    $('jw-body').textContent = JSON.stringify(body, null, 2);
    var rows = [], now = Date.now() / 1000, state = 'ok', msg = 'Decoded. Algorithm: ' + (header.alg || 'not set');
    Object.keys(body).forEach(function (k) {
      if (!NAMES[k]) { return; }
      var v = body[k], shown = (k === 'exp' || k === 'nbf' || k === 'iat') && typeof v === 'number' ? when(v) : (Array.isArray(v) ? v.join(', ') : String(v));
      rows.push('<tr><th scope="row">' + NAMES[k] + ' <code>' + k + '</code></th><td>' + T.esc(shown) + '</td></tr>');
    });
    if (typeof body.exp === 'number' && body.exp < now) { state = 'error'; msg += ' · Expired ' + when(body.exp).replace(/^.*\(/, '').replace(/\)$/, ''); }
    else if (typeof body.nbf === 'number' && body.nbf > now) { state = 'error'; msg += ' · Not valid yet'; }
    else if (typeof body.exp === 'number') { msg += ' · Not expired'; }
    if (String(header.alg).toLowerCase() === 'none') { state = 'error'; msg += ' · Unsigned token (alg: none)'; }
    T.status(status, msg, state);
    if (rows.length) { $('jw-claims').innerHTML = '<table class="gt-kv"><tbody>' + rows.join('') + '</tbody></table>'; $('jw-claims').hidden = false; }
  }
  function verify() {
    var vs = $('jw-vstatus');
    if (!parts) { T.status(vs, 'Paste a token first.', 'error'); return; }
    var alg = String(header.alg || ''), hash = { HS256: 'SHA-256', HS384: 'SHA-384', HS512: 'SHA-512' }[alg];
    if (!hash) { T.status(vs, alg + ' is not an HMAC algorithm. Verify it with the issuer\'s public key on your server.', 'error'); return; }
    if (!window.crypto || !crypto.subtle) { T.status(vs, 'Signature checks need a secure (HTTPS) page.', 'error'); return; }
    var keyBytes;
    try { keyBytes = $('jw-b64').checked ? b64url($('jw-secret').value.trim()) : T.utf8.encode($('jw-secret').value); } catch (e) { T.status(vs, 'The secret is not valid Base64.', 'error'); return; }
    if (!keyBytes.length) { T.status(vs, 'Enter the secret.', 'error'); return; }
    crypto.subtle.importKey('raw', keyBytes, { name: 'HMAC', hash: hash }, false, ['verify']).then(function (key) {
      return crypto.subtle.verify('HMAC', key, b64url(parts[2]), T.utf8.encode(parts[0] + '.' + parts[1]));
    }).then(function (ok) {
      T.status(vs, ok ? 'Signature valid (' + alg + ')' : 'Signature does not match this secret', ok ? 'ok' : 'error');
    }, function (e) { T.status(vs, 'Could not verify: ' + e.message, 'error'); });
  }
  input.addEventListener('input', run);
  $('jw-verify').addEventListener('click', verify);
  $('jw-clear').addEventListener('click', function () { input.value = ''; $('jw-secret').value = ''; run(); });
  $('jw-sample').addEventListener('click', function () {
    // HS256, secret "your-256-bit-secret"
    var now = Math.floor(Date.now() / 1000);
    var enc = function (o) { return T.bytesToBase64(T.utf8.encode(JSON.stringify(o))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
    var h = enc({ alg: 'HS256', typ: 'JWT' }), b = enc({ sub: 'user-123', name: 'Sample User', scope: 'read:orders', iat: now, exp: now + 3600, iss: 'https://auth.example.com' });
    crypto.subtle.importKey('raw', T.utf8.encode('your-256-bit-secret'), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']).then(function (k) {
      return crypto.subtle.sign('HMAC', k, T.utf8.encode(h + '.' + b));
    }).then(function (sig) {
      input.value = h + '.' + b + '.' + T.bytesToBase64(new Uint8Array(sig)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
      $('jw-secret').value = 'your-256-bit-secret';
      run();
    });
  });
}());
