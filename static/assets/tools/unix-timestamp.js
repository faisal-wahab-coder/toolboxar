/* Unix timestamp converter with IANA time zones (Intl) */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, paused = false;
  var local = Intl.DateTimeFormat().resolvedOptions().timeZone || 'UTC';
  var zones = (Intl.supportedValuesOf ? Intl.supportedValuesOf('timeZone') : ['UTC', 'Europe/London', 'Asia/Riyadh', 'Asia/Dubai', 'America/New_York', 'Asia/Tokyo']);
  if (zones.indexOf('UTC') === -1) { zones.unshift('UTC'); }
  var sel = $('ux-tz');
  sel.innerHTML = '<option value="' + local + '">Your time zone (' + local + ')</option><option value="UTC">UTC</option>' + zones.filter(function (z) { return z !== 'UTC'; }).map(function (z) { return '<option>' + z + '</option>'; }).join('');
  function tick() { if (!paused) { $('ux-now').textContent = Math.floor(Date.now() / 1000); } }
  setInterval(tick, 1000); tick();
  function inZone(d, tz, opts) { return new Intl.DateTimeFormat('en-GB', Object.assign({ timeZone: tz, dateStyle: 'full', timeStyle: 'long' }, opts || {})).format(d); }
  function offsetOf(d, tz) { // minutes ahead of UTC for this instant in tz
    var p = {}; new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).formatToParts(d).forEach(function (x) { p[x.type] = x.value; });
    return (Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second) - Math.floor(d.getTime() / 1000) * 1000) / 60000;
  }
  function isoIn(d, tz) {
    var off = offsetOf(d, tz), local = new Date(d.getTime() + off * 60000).toISOString().replace('Z', '').replace(/\.000$/, '');
    var s = off >= 0 ? '+' : '-', a = Math.abs(off);
    return local + (off === 0 ? 'Z' : s + ('0' + Math.floor(a / 60)).slice(-2) + ':' + ('0' + a % 60).slice(-2));
  }
  function rel(ms) {
    var diff = (ms - Date.now()) / 1000, a = Math.abs(diff), rtf = new Intl.RelativeTimeFormat('en', { numeric: 'auto' });
    var units = [['year', 31536000], ['month', 2592000], ['day', 86400], ['hour', 3600], ['minute', 60], ['second', 1]];
    for (var i = 0; i < units.length; i++) { if (a >= units[i][1] || i === units.length - 1) { return rtf.format(Math.round(diff / units[i][1]), units[i][0]); } }
  }
  function table(rows) { return '<table class="gt-kv"><tbody>' + rows.map(function (r) { return '<tr><th scope="row">' + r[0] + '</th><td><code>' + T.esc(r[1]) + '</code></td><td><button type="button" class="btn btn-outline-primary btn-sm" data-copy-text="' + T.esc(r[1]) + '">Copy</button></td></tr>'; }).join('') + '</tbody></table>'; }
  function fromTs() {
    var box = $('ux-date-out'), raw = $('ux-ts').value.trim().replace(/[_,\s]/g, '');
    if (!raw) { box.hidden = true; return; }
    if (!/^-?\d+(\.\d+)?$/.test(raw)) { box.hidden = false; box.innerHTML = '<p class="gt-status gt-status-error">Enter a number.</p>'; return; }
    var unit = $('ux-unit').value, digits = raw.replace(/^-/, '').split('.')[0].length;
    if (unit === 'auto') { unit = digits <= 11 ? 's' : digits <= 14 ? 'ms' : digits <= 17 ? 'us' : 'ns'; }
    var ms = unit === 's' ? parseFloat(raw) * 1000 : unit === 'ms' ? parseFloat(raw) : unit === 'us' ? parseFloat(raw) / 1000 : parseFloat(raw) / 1e6;
    var d = new Date(ms), tz = sel.value;
    if (isNaN(d.getTime())) { box.hidden = false; box.innerHTML = '<p class="gt-status gt-status-error">That timestamp is outside the range JavaScript dates support.</p>'; return; }
    box.innerHTML = '<p class="gt-note" style="margin:0 0 6px">Read as ' + { s: 'seconds', ms: 'milliseconds', us: 'microseconds', ns: 'nanoseconds' }[unit] + '.</p>' + table([
      ['In ' + tz, inZone(d, tz)], ['ISO 8601 (' + tz + ')', isoIn(d, tz)], ['ISO 8601 (UTC)', d.toISOString()], ['RFC 2822 / HTTP date', d.toUTCString()], ['Relative', rel(ms)],
      ['Seconds', String(Math.floor(ms / 1000))], ['Milliseconds', String(Math.floor(ms))]]);
    box.hidden = false;
  }
  function fromDate() {
    var box = $('ux-ts-out'), v = $('ux-date').value;
    if (!v) { box.hidden = true; return; }
    var m = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?/.exec(v);
    if (!m) { box.hidden = true; return; }
    var tz = sel.value, guess = Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], +(m[6] || 0));
    var ms = guess - offsetOf(new Date(guess), tz) * 60000;
    ms = guess - offsetOf(new Date(ms), tz) * 60000; // second pass settles DST edges
    var d = new Date(ms);
    box.innerHTML = table([['Seconds', String(Math.floor(ms / 1000))], ['Milliseconds', String(ms)], ['ISO 8601 (UTC)', d.toISOString()], ['ISO 8601 (' + tz + ')', isoIn(d, tz)]]);
    box.hidden = false;
  }
  function nowInZone() {
    var p = {}; new Intl.DateTimeFormat('en-US', { timeZone: sel.value, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    $('ux-date').value = p.year + '-' + p.month + '-' + p.day + 'T' + p.hour + ':' + p.minute + ':' + p.second; fromDate();
  }
  $('ux-ts').addEventListener('input', fromTs); $('ux-unit').addEventListener('change', fromTs);
  $('ux-date').addEventListener('input', fromDate);
  sel.addEventListener('change', function () { fromTs(); fromDate(); T.setParams({ tz: sel.value === local ? '' : sel.value }); });
  $('ux-now-btn').addEventListener('click', nowInZone);
  $('ux-copy-s').addEventListener('click', function () { T.copy(String(Math.floor(Date.now() / 1000)), this); });
  $('ux-copy-ms').addEventListener('click', function () { T.copy(String(Date.now()), this); });
  $('ux-pause').addEventListener('click', function () { paused = !paused; this.textContent = paused ? 'Resume' : 'Pause'; tick(); });
  var p = T.getParams();
  if (p.tz && zones.indexOf(p.tz) !== -1) { sel.value = p.tz; }
  $('ux-ts').value = String(Math.floor(Date.now() / 1000)); fromTs(); nowInZone();
}());
