/* Cron expression builder/explainer (standard 5-field, Vixie semantics) */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var MON = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
  var DOW = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'];
  var MONTH_NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var DAY_NAMES = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var F = [{ name: 'minute', min: 0, max: 59 }, { name: 'hour', min: 0, max: 23 }, { name: 'day of month', min: 1, max: 31 }, { name: 'month', min: 1, max: 12, names: MON, off: 1 }, { name: 'day of week', min: 0, max: 7, names: DOW, off: 0 }];
  var MACROS = { '@yearly': '0 0 1 1 *', '@annually': '0 0 1 1 *', '@monthly': '0 0 1 * *', '@weekly': '0 0 * * 0', '@daily': '0 0 * * *', '@midnight': '0 0 * * *', '@hourly': '0 * * * *' };
  function val(s, f) {
    if (f.names) { var i = f.names.indexOf(s.toUpperCase()); if (i !== -1) { return i + f.off; } }
    if (!/^\d+$/.test(s)) { throw new Error('"' + s + '" is not valid in the ' + f.name + ' field'); }
    var n = +s; if (n < f.min || n > f.max) { throw new Error(f.name + ' must be ' + f.min + '–' + f.max + ' (got ' + n + ')'); }
    return n;
  }
  function parseField(str, f) {
    var set = {};
    str.split(',').forEach(function (part) {
      if (!part) { throw new Error('Empty item in the ' + f.name + ' field'); }
      var m = /^(.+?)(?:\/(\d+))?$/.exec(part), range = m[1], step = m[2] ? +m[2] : 1, lo, hi;
      if (step < 1) { throw new Error('Step must be at least 1'); }
      if (range === '*') { lo = f.min; hi = f.max; }
      else if (range.indexOf('-') > 0) { var r = range.split('-'); lo = val(r[0], f); hi = val(r[1], f); if (lo > hi) { throw new Error('Range ' + range + ' runs backwards in the ' + f.name + ' field'); } }
      else { lo = val(range, f); hi = m[2] ? f.max : lo; }
      for (var v = lo; v <= hi; v += step) { set[f.name === 'day of week' && v === 7 ? 0 : v] = true; }
    });
    return set;
  }
  function parse(expr) {
    expr = expr.trim().replace(/\s+/g, ' ');
    if (expr === '@reboot') { return { reboot: true }; }
    if (MACROS[expr.toLowerCase()]) { expr = MACROS[expr.toLowerCase()]; }
    var parts = expr.split(' ');
    if (parts.length === 6 || parts.length === 7) { throw new Error('That has ' + parts.length + ' fields, like Quartz or Spring cron with seconds. Standard cron has 5.'); }
    if (parts.length !== 5) { throw new Error('Standard cron has 5 fields (minute hour day month weekday); this has ' + parts.length + '.'); }
    return { parts: parts, sets: parts.map(function (p, i) { return parseField(p, F[i]); }), domStar: parts[2] === '*', dowStar: parts[4] === '*' || parts[4] === '*/1' };
  }
  function list(arr) { return arr.length < 2 ? arr.join('') : arr.slice(0, -1).join(', ') + ' and ' + arr[arr.length - 1]; }
  function ord(n) { var s = ['th', 'st', 'nd', 'rd'], v = n % 100; return n + (s[(v - 20) % 10] || s[v] || s[0]); }
  function descField(str, f, fmt) {
    if (str === '*') { return null; }
    return list(str.split(',').map(function (part) {
      var m = /^(.+?)(?:\/(\d+))?$/.exec(part), range = m[1], step = m[2];
      if (range === '*' && step) { return 'every ' + (step === '1' ? '' : ord(+step) + ' ') + f.name; }
      if (range.indexOf('-') > 0) { var r = range.split('-'); return (step ? 'every ' + ord(+step) + ' ' + f.name + ' from ' : '') + fmt(val(r[0], f)) + ' through ' + fmt(val(r[1], f)); }
      return (step ? 'every ' + ord(+step) + ' ' + f.name + ' from ' : '') + fmt(val(range, f));
    }));
  }
  function pad(n) { return ('0' + n).slice(-2); }
  function describe(c) {
    var p = c.parts, single = /^\d+$/;
    var time;
    if (single.test(p[0]) && single.test(p[1])) { time = 'At ' + pad(+p[1]) + ':' + pad(+p[0]); }
    else if (single.test(p[0]) && p[1] === '*') { time = 'At minute ' + p[0] + ' past every hour'; }
    else if (p[0] === '*' && p[1] === '*') { time = 'Every minute'; }
    else if (/^\*\/\d+$/.test(p[0]) && p[1] === '*') { time = 'Every ' + p[0].slice(2) + ' minutes'; }
    else {
      var mins = p[0] === '*' ? 'every minute' : /^\*\/\d+$/.test(p[0]) ? 'every ' + p[0].slice(2) + ' minutes' : 'at minute ' + descField(p[0], F[0], String);
      var hrs = p[1] === '*' ? '' : ' past hour ' + descField(p[1], F[1], function (h) { return pad(h) + ':00'; });
      if (p[1] !== '*' && /^\*\/\d+$/.test(p[0])) { hrs = ', between ' + descField(p[1], F[1], function (h) { return pad(h) + ':00'; }).replace(/ through /g, ' and ').replace(/(\d\d):00$/, '$1:59'); }
      time = mins.charAt(0).toUpperCase() + mins.slice(1) + hrs;
    }
    var dom = descField(p[2], F[2], String), mon = descField(p[3], F[3], function (m) { return MONTH_NAMES[m - 1]; });
    var dow = descField(p[4], F[4], function (d) { return DAY_NAMES[d % 7]; });
    var days = '';
    if (dom && dow) { days = ' on day ' + dom + ' of the month, and on ' + dow; }
    else if (dom) { days = ' on day ' + dom + ' of the month'; }
    else if (dow) { days = ' on ' + dow; }
    return time + days + (mon ? ', in ' + mon : '') + '.';
  }
  function matches(c, d, utc) {
    var g = function (n) { return d[(utc ? 'getUTC' : 'get') + n](); };
    if (!c.sets[0][g('Minutes')] || !c.sets[1][g('Hours')] || !c.sets[3][g('Month') + 1]) { return false; }
    var domOk = !!c.sets[2][g('Date')], dowOk = !!c.sets[4][g('Day')];
    if (c.domStar || c.dowStar) { return domOk && dowOk; }
    return domOk || dowOk;
  }
  function next(c, count, utc) {
    var d = new Date(); d.setSeconds(0, 0); d.setTime(d.getTime() + 60000);
    var out = [], limit = 60 * 24 * 366 * 5;
    for (var i = 0; i < limit && out.length < count; i++) {
      var month = (utc ? d.getUTCMonth() : d.getMonth()) + 1;
      if (!c.sets[3][month]) { // jump to the first day of next month
        if (utc) { d = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1)); } else { d = new Date(d.getFullYear(), d.getMonth() + 1, 1); }
        continue;
      }
      var hour = utc ? d.getUTCHours() : d.getHours();
      if (!c.sets[1][hour]) { d.setTime(d.getTime() + (60 - (utc ? d.getUTCMinutes() : d.getMinutes())) * 60000); continue; }
      if (matches(c, d, utc)) { out.push(new Date(d.getTime())); }
      d.setTime(d.getTime() + 60000);
    }
    return out;
  }
  var expr = $('cr-expr'), fields = [0, 1, 2, 3, 4].map(function (i) { return $('cr-f' + i); });
  function run(fromFields) {
    var st = $('cr-status'), ol = $('cr-next');
    if (fromFields) { expr.value = fields.map(function (f) { return f.value.trim() || '*'; }).join(' '); }
    var c;
    try { c = parse(expr.value); } catch (e) { T.status(st, e.message, 'error'); ol.innerHTML = ''; return; }
    if (c.reboot) { T.status(st, 'Runs once when the machine (or cron daemon) starts.', 'ok'); ol.innerHTML = ''; return; }
    if (!fromFields) { c.parts.forEach(function (p, i) { fields[i].value = p; }); }
    T.status(st, describe(c), 'ok');
    var utc = $('cr-tz').value === 'utc', runs = next(c, 8, utc);
    var fmt = new Intl.DateTimeFormat('en-GB', { weekday: 'short', year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit', timeZone: utc ? 'UTC' : undefined });
    ol.innerHTML = runs.length ? runs.map(function (d) { return '<li>' + fmt.format(d) + (utc ? ' UTC' : '') + '</li>'; }).join('') : '<li>No run in the next five years (for example 30 February).</li>';
    T.setParams({ cron: expr.value.trim() === '*/15 9-17 * * 1-5' ? '' : expr.value.trim() });
  }
  expr.addEventListener('input', function () { run(false); });
  fields.forEach(function (f) { f.addEventListener('input', function () { run(true); }); });
  $('cr-tz').addEventListener('change', function () { run(false); });
  $('cr').addEventListener('click', function (e) { var b = e.target.closest('[data-cron]'); if (b) { expr.value = b.getAttribute('data-cron'); run(false); } });
  var p = T.getParams(); if (p.cron) { expr.value = p.cron; }
  run(false);
}());
