/* Regex pattern library: common patterns with explanations, sample input, live per-line testing, extra
   checks a regex can't do (IBAN checksum, real dates), and copy-ready code for JavaScript, Python and Java. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc;
  function ibanOk(s) { // ISO 13616 mod-97 check
    s = s.replace(/\s+/g, '').toUpperCase(); var r = s.slice(4) + s.slice(0, 4), m = 0;
    for (var i = 0; i < r.length; i++) { var c = r.charCodeAt(i), v = c >= 65 ? String(c - 55) : r[i]; for (var j = 0; j < v.length; j++) { m = (m * 10 + (+v[j])) % 97; } }
    return m === 1;
  }
  function dateOk(s) { var p = s.split('-'), d = new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])); return d.getUTCFullYear() === +p[0] && d.getUTCMonth() === +p[1] - 1 && d.getUTCDate() === +p[2]; }
  var P = [
    { id: 'email', cat: 'Web', name: 'Email address (HTML form rule)', re: "^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$", f: '',
      about: 'The exact rule browsers use for <input type="email">, from the HTML standard. It deliberately ignores rare forms the email RFCs allow; the only real test of an address is sending to it.',
      src: ['HTML Standard: valid email address', 'https://html.spec.whatwg.org/multipage/input.html#valid-e-mail-address'],
      ok: ['name@example.com', 'first.last+tag@sub.example.co.uk'], bad: ['name@', 'name @example.com', 'name@-example.com'] },
    { id: 'url', cat: 'Web', name: 'Web address (http or https)', re: '^https?:\\/\\/[^\\s/$.?#][^\\s]*$', f: 'i',
      about: 'A quick check that text looks like an http(s) link. In JavaScript, new URL(text) is stricter and also splits the parts.',
      ok: ['https://toolboxar.com/all-tools/', 'http://localhost:8080/a?b=c'], bad: ['www.example.com', 'ftp://example.com', 'https:// spaced.com'] },
    { id: 'slug', cat: 'Web', name: 'URL slug', re: '^[a-z0-9]+(?:-[a-z0-9]+)*$', f: '', about: 'Lowercase letters and digits separated by single hyphens.', ok: ['free-online-tools', 'version-8'], bad: ['Free-Tools', 'double--hyphen', '-leading'] },
    { id: 'hex', cat: 'Web', name: 'CSS hex colour', re: '^#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$', f: '', about: '3, 4, 6 or 8 hex digits: #rgb, #rgba, #rrggbb and #rrggbbaa.',
      src: ['CSS Color Module Level 4: hex colours', 'https://www.w3.org/TR/css-color-4/#hex-notation'], ok: ['#d90000', '#fff', '#16181dcc'], bad: ['d90000', '#ggg', '#12345'] },
    { id: 'ipv4', cat: 'Network', name: 'IPv4 address', re: '^(?:(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)\\.){3}(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)$', f: '', about: 'Four numbers 0–255 without leading zeros.',
      ok: ['192.168.1.1', '8.8.8.8', '255.255.255.255'], bad: ['256.1.1.1', '01.2.3.4', '1.2.3'] },
    { id: 'ipv6', cat: 'Network', name: 'IPv6 address', re: '^(?:(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|:(?:(?::[0-9a-fA-F]{1,4}){1,7}|:))$', f: '',
      about: 'Full and compressed (::) forms. It doesn’t accept zone IDs (%eth0) or an embedded IPv4 part (::ffff:1.2.3.4).', ok: ['2001:db8::1', '::1', 'fe80:0:0:0:200:f8ff:fe21:67cf'], bad: ['2001:db8:::1', '12345::1', '1:2:3:4:5:6:7:8:9'] },
    { id: 'mac', cat: 'Network', name: 'MAC address', re: '^(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}$', f: '', about: 'Six hex pairs separated by colons or hyphens.', ok: ['00:1A:2B:3C:4D:5E', 'a4-5e-60-ff-01-02'], bad: ['001A2B3C4D5E', '00:1A:2B:3C:4D'] },
    { id: 'uuid', cat: 'Identifiers', name: 'UUID (versions 1–8)', re: '^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$', f: 'i',
      about: 'The 8-4-4-4-12 layout with a version digit of 1 to 8 and the RFC variant bits (8, 9, a or b).', src: ['RFC 9562: UUIDs', 'https://www.rfc-editor.org/rfc/rfc9562'],
      ok: ['123e4567-e89b-42d3-a456-426614174000', '01890a5d-ac96-774b-bcce-b302099a8057'], bad: ['123e4567-e89b-02d3-a456-426614174000', '123e4567e89b42d3a456426614174000'] },
    { id: 'semver', cat: 'Identifiers', name: 'Semantic version', re: '^(0|[1-9]\\d*)\\.(0|[1-9]\\d*)\\.(0|[1-9]\\d*)(?:-((?:0|[1-9]\\d*|\\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\\.(?:0|[1-9]\\d*|\\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\\+([0-9a-zA-Z-]+(?:\\.[0-9a-zA-Z-]+)*))?$', f: '',
      about: 'The pattern published with the SemVer 2.0.0 specification: major.minor.patch, optional pre-release and build metadata.', src: ['semver.org: Semantic Versioning 2.0.0', 'https://semver.org/'],
      ok: ['1.4.0', '2.0.0-rc.1+build.5'], bad: ['1.4', '01.2.3', 'v1.2.3'] },
    { id: 'jwt', cat: 'Identifiers', name: 'JSON Web Token (shape)', re: '^[A-Za-z0-9_-]+\\.[A-Za-z0-9_-]+\\.[A-Za-z0-9_-]*$', f: '', about: 'Three base64url parts separated by dots. Checks the shape only, not the signature.',
      ok: ['eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0.c2lnbmF0dXJl'], bad: ['eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxIn0', 'a.b.c.d'] },
    { id: 'date', cat: 'Dates and times', name: 'Date (YYYY-MM-DD)', re: '^\\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\\d|3[01])$', f: '', extra: dateOk, extraName: 'real calendar date',
      about: 'ISO 8601 calendar dates. A regex can’t know month lengths, so 2026-02-30 passes it; the extra check here catches that.', ok: ['2026-12-06', '2024-02-29'], bad: ['2026-13-01', '2026-02-30', '06-12-2026'] },
    { id: 'time', cat: 'Dates and times', name: 'Time (24-hour)', re: '^(?:[01]\\d|2[0-3]):[0-5]\\d(?::[0-5]\\d)?$', f: '', about: 'HH:MM with optional :SS, 00:00 to 23:59.', ok: ['09:30', '23:59:59'], bad: ['24:00', '9:30', '12:60'] },
    { id: 'sa-mobile', cat: 'Saudi Arabia and UAE', name: 'Saudi mobile number', re: '^(?:\\+966|00966|0)5\\d{8}$', f: '',
      about: 'Saudi mobile numbers start with 5 followed by eight digits: 05XXXXXXXX nationally, +966 5XXXXXXXX internationally. Strip spaces and dashes first. This checks the structure, not whether the number is in service.',
      src: ['ITU: Saudi Arabia national numbering plan (mobile NDC 5 + eight digits)', 'https://www.itu.int/itudoc/itu-t/number/s/sau/85619_ww9.doc'], ok: ['0501234567', '+966551234567', '00966531234567'], bad: ['0601234567', '+96605123456', '501234567'] },
    { id: 'ae-mobile', cat: 'Saudi Arabia and UAE', name: 'UAE mobile number', re: '^(?:\\+971|00971|0)5\\d{8}$', f: '',
      about: 'UAE mobile numbers are 5X followed by seven digits: 05X XXX XXXX nationally, +971 5X XXX XXXX internationally. Strip spaces and dashes first. The second digit depends on the operator, and with number portability it no longer says which one.',
      src: ['ITU: United Arab Emirates national numbering plan', 'https://www.itu.int/itudoc/itu-t/number/u/are/74497_ww9.doc'], ok: ['0501234567', '+971551234567'], bad: ['0401234567', '+97105512345', '05512345'] },
    { id: 'iban', cat: 'Saudi Arabia and UAE', name: 'IBAN (any country, with checksum)', re: '^[A-Z]{2}\\d{2}[A-Z0-9]{11,30}$', f: '', extra: ibanOk, extraName: 'ISO 13616 checksum (mod 97)', strip: true,
      about: 'Two-letter country code, two check digits and the account part. The regex checks the shape; the extra check runs the mod-97 checksum, which catches typos. Spaces are removed first.',
      src: ['SWIFT: IBAN registry', 'https://www.swift.com/standards/data-standards/iban-international-bank-account-number'], ok: ['SA0380000000608010167519', 'AE070331234567890123456', 'GB82 WEST 1234 5698 7654 32'], bad: ['SA0480000000608010167519', 'AE07033123456789012345'] },
    { id: 'sa-iban', cat: 'Saudi Arabia and UAE', name: 'Saudi IBAN', re: '^SA\\d{2}\\d{2}[A-Z0-9]{18}$', f: '', extra: ibanOk, extraName: 'ISO 13616 checksum (mod 97)', strip: true,
      about: '24 characters: SA, two check digits, a two-digit bank code and 18 account characters.', src: ['SWIFT: IBAN registry', 'https://www.swift.com/standards/data-standards/iban-international-bank-account-number'], ok: ['SA0380000000608010167519'], bad: ['SA03800000006080101675', 'AE070331234567890123456'] },
    { id: 'ae-iban', cat: 'Saudi Arabia and UAE', name: 'UAE IBAN', re: '^AE\\d{2}\\d{3}\\d{16}$', f: '', extra: ibanOk, extraName: 'ISO 13616 checksum (mod 97)', strip: true,
      about: '23 characters: AE, two check digits, a three-digit bank code and a 16-digit account number.', src: ['SWIFT: IBAN registry', 'https://www.swift.com/standards/data-standards/iban-international-bank-account-number'], ok: ['AE070331234567890123456'], bad: ['AE07033123456789012345', 'SA0380000000608010167519'] },
    { id: 'eid', cat: 'Saudi Arabia and UAE', name: 'Emirates ID number (format)', re: '^784-?\\d{4}-?\\d{7}-?\\d$', f: '',
      about: '15 digits starting with 784 (the UAE’s ISO 3166 numeric code), usually written 784-YYYY-NNNNNNN-C. This checks the format only; it doesn’t verify the last (check) digit or that the ID exists.', ok: ['784-1990-1234567-1', '784199012345671'], bad: ['785-1990-1234567-1', '784-1990-123456-1'] },
    { id: 'password', cat: 'Text', name: 'Password: 12+ characters with mixed types', re: '^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[^\\w\\s]).{12,}$', f: '',
      about: 'At least 12 characters with a lowercase and uppercase letter, a digit and a symbol. NIST’s current guidance prefers length and a check against breached passwords over composition rules like these.', src: ['NIST SP 800-63B: Digital identity guidelines', 'https://pages.nist.gov/800-63-4/sp800-63b.html'],
      ok: ['Tv-Remote-2026!', 'abcDEF123$%^'], bad: ['short1A!', 'alllowercase123!'] },
    { id: 'username', cat: 'Text', name: 'Username', re: '^[a-zA-Z0-9_]{3,16}$', f: '', about: '3 to 16 letters, digits or underscores. Adjust the lengths to your rules.', ok: ['faisal_w', 'tv2026'], bad: ['ab', 'has space', 'émile'] },
    { id: 'arabic', cat: 'Text', name: 'Arabic text only', re: '^[\\u0600-\\u06FF\\s]+$', f: 'u', about: 'Letters from the Arabic Unicode block (U+0600–U+06FF), including Arabic-Indic digits, and spaces.', ok: ['مرحبا بالعالم', '١٢٣'], bad: ['مرحبا world', 'abc'] },
    { id: 'dupword', cat: 'Text', name: 'Repeated word', re: '\\b(\\w+)\\s+\\1\\b', f: 'gi', find: true, about: 'Finds a word typed twice in a row, such as “the the”.', ok: ['Press the the Back key'], bad: ['Press the Back key'] },
    { id: 'trim', cat: 'Text', name: 'Leading or trailing spaces', re: '^\\s+|\\s+$', f: 'gm', find: true, about: 'Finds spaces at the start or end of each line. Replace with nothing to trim.', ok: ['  indented', 'trailing   '], bad: ['clean line'] }
  ];
  var cur = P[0];
  function cats() { var s = []; P.forEach(function (p) { if (s.indexOf(p.cat) < 0) { s.push(p.cat); } }); return s; }
  $('rp-list').innerHTML = cats().map(function (c) {
    return '<div class="rp-cat"><p class="rp-cat-h">' + esc(c) + '</p>' + P.filter(function (p) { return p.cat === c; }).map(function (p) {
      return '<button type="button" class="rp-item" data-id="' + p.id + '" aria-pressed="false">' + esc(p.name) + '</button>';
    }).join('') + '</div>';
  }).join('');
  function test() {
    var re; try { re = new RegExp(cur.re, cur.f.replace('g', '')); } catch (e) { $('rp-res').innerHTML = '<p class="gt-status error">' + esc(e.message) + '</p>'; return; }
    var lines = $('rp-text').value.split('\n');
    $('rp-res').innerHTML = '<ul class="rp-lines">' + lines.map(function (l) {
      if (!l.trim()) { return ''; }
      var v = cur.strip ? l.replace(/\s+/g, '').toUpperCase() : l, m = cur.find ? new RegExp(cur.re, cur.f).test(v) : re.test(v);
      var ex = m && cur.extra ? cur.extra(v) : null, ok = m && ex !== false;
      var why = cur.find ? (m ? 'found' : 'not found') : m ? (ex === false ? 'shape matches, fails the ' + cur.extraName : (cur.extra ? 'matches, passes the ' + cur.extraName : 'matches')) : 'no match';
      return '<li class="' + (ok ? 'rp-y' : 'rp-n') + '"><span class="rp-mark" aria-hidden="true">' + (ok ? '✓' : '✕') + '</span><code dir="auto">' + esc(l) + '</code><span class="rp-why">' + why + '</span></li>';
    }).join('') + '</ul>';
  }
  function codeFor(lang) {
    var r = cur.re, f = cur.f;
    if (lang === 'js') { return '/' + r.replace(/\//g, '\\/') + '/' + f; }
    if (lang === 'py') { var pf = (f.indexOf('i') >= 0 ? 're.IGNORECASE' : '') + (f.indexOf('m') >= 0 ? (f.indexOf('i') >= 0 ? ' | ' : '') + 're.MULTILINE' : ''); return 're.compile(r"' + r.replace(/"/g, '\\"') + '"' + (pf ? ', ' + pf : '') + ')'; }
    return 'Pattern.compile("' + r.replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '"' + (f.indexOf('i') >= 0 ? ', Pattern.CASE_INSENSITIVE' : '') + ')';
  }
  function show(p) {
    cur = p;
    Array.prototype.forEach.call(document.querySelectorAll('.rp-item'), function (b) { var on = b.getAttribute('data-id') === p.id; b.className = 'rp-item' + (on ? ' is-on' : ''); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    $('rp-name').textContent = p.name;
    $('rp-about').textContent = p.about;
    $('rp-src').innerHTML = p.src ? 'Source: <a href="' + esc(p.src[1]) + '" target="_blank" rel="noopener">' + esc(p.src[0]) + '</a>' : '';
    $('rp-re').textContent = '/' + p.re + '/' + p.f;
    $('rp-text').value = p.ok.concat(p.bad).join('\n');
    $('rp-open').href = '../regex-tester/?p=' + encodeURIComponent(p.re) + '&f=' + encodeURIComponent(p.f.indexOf('g') < 0 ? p.f + 'gm' : p.f) + '&t=' + encodeURIComponent(p.ok.concat(p.bad).join('\n'));
    $('rp-note').textContent = p.extra ? 'Lines are also checked with: ' + p.extraName + '.' : '';
    test();
    T.setParams({ p: p.id });
  }
  $('rp-list').addEventListener('click', function (e) { var b = e.target.closest('.rp-item'); if (b) { show(P.filter(function (p) { return p.id === b.getAttribute('data-id'); })[0]); } });
  $('rp-text').addEventListener('input', T.debounce(test, 150));
  ['js', 'py', 'java'].forEach(function (l) { $('rp-c-' + l).addEventListener('click', function () { T.copy(codeFor(l), this); }); });
  var q = T.getParams().p, start = P.filter(function (p) { return p.id === q; })[0];
  show(start || P[0]);
  window.FWRegexPatterns = P; // for tests
}());
