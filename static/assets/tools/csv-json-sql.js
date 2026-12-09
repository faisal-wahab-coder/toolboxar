/* CSV / TSV / JSON / SQL INSERT converter. RFC 4180 CSV parsing (quoted fields, doubled quotes, line
   breaks inside quotes), type detection, CREATE TABLE inference and dialect-specific quoting. In the browser only. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc;
  var table = { cols: [], rows: [] }; // rows: arrays of raw strings (CSV) or values (JSON)

  function detectDelim(text) {
    var first = text.split(/\r?\n/).slice(0, 5).join('\n'), best = ',', n = -1;
    [',', ';', '\t', '|'].forEach(function (d) { var c = first.split(d).length; if (c > n) { n = c; best = d; } });
    return best;
  }
  function parseCsv(text, d) {
    var rows = [], row = [], f = '', q = false, i = 0, c;
    text = text.replace(/^﻿/, '');
    for (; i < text.length; i++) {
      c = text[i];
      if (q) {
        if (c === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else { q = false; } } else { f += c; }
      } else if (c === '"' && f === '') { q = true; }
      else if (c === d) { row.push(f); f = ''; }
      else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') { i++; } row.push(f); rows.push(row); row = []; f = ''; }
      else { f += c; }
    }
    if (q) { throw new Error('A quoted field is never closed (a " is missing).'); }
    if (f !== '' || row.length) { row.push(f); rows.push(row); }
    return rows.filter(function (r) { return !(r.length === 1 && r[0] === ''); });
  }
  function load() {
    var text = $('cj-in').value, from = $('cj-from').value;
    if (!text.trim()) { table = { cols: [], rows: [] }; return ''; }
    if (from === 'json' || (from === 'auto' && /^\s*[\[{]/.test(text))) {
      var j = JSON.parse(text);
      if (!Array.isArray(j)) { j = Array.isArray(j.data) ? j.data : [j]; }
      if (j.every(Array.isArray)) {
        var hdr = $('cj-header').checked && j.length > 1;
        table = { cols: hdr ? j[0].map(String) : j[0].map(function (_, k) { return 'col' + (k + 1); }), rows: hdr ? j.slice(1) : j };
      } else {
        var cols = []; j.forEach(function (o) { if (o && typeof o === 'object') { Object.keys(o).forEach(function (k) { if (cols.indexOf(k) < 0) { cols.push(k); } }); } });
        table = { cols: cols, rows: j.map(function (o) { return cols.map(function (k) { var v = o ? o[k] : undefined; return v !== null && typeof v === 'object' ? JSON.stringify(v) : v; }); }) };
      }
      table.typed = true;
      return 'JSON, ' + table.rows.length + ' rows × ' + table.cols.length + ' columns';
    }
    var d = $('cj-delim').value === 'auto' ? detectDelim(text) : $('cj-delim').value, rows = parseCsv(text, d);
    var w = Math.max.apply(null, rows.map(function (r) { return r.length; }));
    var head = $('cj-header').checked ? rows.shift() : [];
    var cols = []; for (var k = 0; k < w; k++) { var h = (head[k] || '').trim() || 'col' + (k + 1), base = h, n = 2; while (cols.indexOf(h) >= 0) { h = base + '_' + n++; } cols.push(h); }
    var uneven = rows.filter(function (r) { return r.length !== w; }).length;
    table = { cols: cols, rows: rows.map(function (r) { var o = r.slice(); while (o.length < w) { o.push(''); } return o; }), typed: false };
    return ({ ',': 'CSV (comma)', ';': 'CSV (semicolon)', '\t': 'TSV (tab)', '|': 'pipe-separated' })[d] + ', ' + rows.length + ' rows × ' + w + ' columns' + (uneven ? ', ' + uneven + ' short rows padded' : '');
  }
  function val(v) { // typed value for JSON/SQL
    if (table.typed || !$('cj-types').checked) { return v === undefined ? null : v; }
    var s = String(v);
    if (s === '') { return null; }
    if (/^-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?$/.test(s) && Math.abs(+s) < 9007199254740991) { return +s; }
    if (/^(true|false)$/i.test(s)) { return s.toLowerCase() === 'true'; }
    if (/^null$/i.test(s)) { return null; }
    return s;
  }
  function colType(i, dialect) {
    var vs = table.rows.map(function (r) { return val(r[i]); }).filter(function (v) { return v !== null && v !== undefined; });
    if (!vs.length) { return 'TEXT'; }
    if (vs.every(function (v) { return typeof v === 'boolean'; })) { return dialect === 'mssql' ? 'BIT' : dialect === 'sqlite' ? 'INTEGER' : 'BOOLEAN'; }
    if (vs.every(function (v) { return typeof v === 'number' && Number.isInteger(v); })) { return vs.some(function (v) { return Math.abs(v) > 2147483647; }) ? 'BIGINT' : 'INTEGER'; }
    if (vs.every(function (v) { return typeof v === 'number'; })) { return dialect === 'mssql' ? 'FLOAT' : dialect === 'sqlite' ? 'REAL' : dialect === 'mysql' ? 'DOUBLE' : 'DOUBLE PRECISION'; }
    var max = Math.max.apply(null, vs.map(function (v) { return String(v).length; }));
    if (dialect === 'mssql') { return max <= 4000 ? 'NVARCHAR(' + Math.max(1, max) + ')' : 'NVARCHAR(MAX)'; }
    if (dialect === 'mysql') { return max <= 255 ? 'VARCHAR(' + Math.max(1, max) + ')' : 'TEXT'; }
    return 'TEXT';
  }
  function qid(s, dialect) {
    if (dialect === 'mysql') { return '`' + String(s).replace(/`/g, '``') + '`'; }
    if (dialect === 'mssql') { return '[' + String(s).replace(/\]/g, ']]') + ']'; }
    return '"' + String(s).replace(/"/g, '""') + '"';
  }
  function sqlv(v, dialect) {
    if (v === null || v === undefined) { return 'NULL'; }
    if (typeof v === 'number') { return String(v); }
    if (typeof v === 'boolean') { return dialect === 'pg' || dialect === 'mysql' ? (v ? 'TRUE' : 'FALSE') : (v ? '1' : '0'); }
    var s = String(v).replace(/'/g, "''");
    if (dialect === 'mysql') { s = s.replace(/\\/g, '\\\\'); }
    return (dialect === 'mssql' ? 'N' : '') + "'" + s + "'";
  }
  function csvField(s, d) { s = s === null || s === undefined ? '' : String(s); return /["\r\n]/.test(s) || s.indexOf(d) >= 0 || /^\s|\s$/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }
  function out() {
    var to = $('cj-to').value, C = table.cols, R = table.rows;
    if (!C.length) { return ''; }
    if (to === 'json' || to === 'ndjson') {
      var objs = R.map(function (r) { var o = {}; C.forEach(function (c, i) { o[c] = val(r[i]); }); return o; });
      return to === 'json' ? JSON.stringify(objs, null, 2) : objs.map(function (o) { return JSON.stringify(o); }).join('\n');
    }
    if (to === 'jsonarr') { return JSON.stringify([C].concat(R.map(function (r) { return r.map(val); })), null, 2); }
    if (to === 'csv') { var d = $('cj-odelim').value; return [C].concat(R).map(function (r) { return r.map(function (v) { return csvField(v, d); }).join(d); }).join('\r\n') + '\r\n'; }
    if (to === 'md') {
      var cell = function (v) { return String(v === null || v === undefined ? '' : v).replace(/\|/g, '\\|').replace(/\r?\n/g, '<br>'); };
      return '| ' + C.map(cell).join(' | ') + ' |\n|' + C.map(function () { return ' --- '; }).join('|') + '|\n' + R.map(function (r) { return '| ' + r.map(cell).join(' | ') + ' |'; }).join('\n') + '\n';
    }
    var dia = $('cj-dialect').value, t = qid($('cj-table').value.trim() || 'items', dia), batch = Math.max(1, Math.min(1000, +$('cj-batch').value || 100)), lines = [];
    if (dia === 'mssql') { batch = Math.min(batch, 1000); }
    if ($('cj-create').checked) { lines.push('CREATE TABLE ' + t + ' (\n' + C.map(function (c, i) { return '  ' + qid(c, dia) + ' ' + colType(i, dia); }).join(',\n') + '\n);\n'); }
    var cols = '(' + C.map(function (c) { return qid(c, dia); }).join(', ') + ')';
    for (var i = 0; i < R.length; i += batch) {
      lines.push('INSERT INTO ' + t + ' ' + cols + ' VALUES\n' + R.slice(i, i + batch).map(function (r) { return '  (' + r.map(function (v) { return sqlv(val(v), dia); }).join(', ') + ')'; }).join(',\n') + ';');
    }
    return lines.join('\n');
  }
  function preview() {
    var C = table.cols, R = table.rows.slice(0, 20);
    $('cj-prev').innerHTML = C.length ? '<table class="table cj-table"><thead><tr>' + C.map(function (c) { return '<th scope="col">' + esc(c) + '</th>'; }).join('') + '</tr></thead><tbody>' +
      R.map(function (r) { return '<tr>' + r.map(function (v) { var x = val(v); return '<td class="' + (x === null ? 'cj-null' : typeof x) + '">' + (x === null ? 'null' : esc(String(x))) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>' +
      (table.rows.length > 20 ? '<p class="cj-more">Showing 20 of ' + table.rows.length + ' rows.</p>' : '') : '';
  }
  function run() {
    T.status($('cj-status'), '');
    var to = $('cj-to').value;
    try {
      var info = load(); $('cj-info').textContent = info ? '(' + info + ')' : '';
      $('cj-out').value = out(); preview();
    } catch (e) { $('cj-out').value = ''; $('cj-prev').innerHTML = ''; T.status($('cj-status'), e.message, 'error'); }
    $('cj-sqlopts').className = 'sc-time cj-sql cj-to-' + to;
  }
  var later = T.debounce(run, 300);
  $('cj-in').addEventListener('input', later);
  ['cj-from', 'cj-delim', 'cj-header', 'cj-to', 'cj-dialect', 'cj-create', 'cj-types', 'cj-odelim'].forEach(function (id) { $(id).addEventListener('change', run); });
  ['cj-table', 'cj-batch'].forEach(function (id) { $(id).addEventListener('input', later); });
  $('cj-file').addEventListener('change', function () {
    var f = this.files[0]; if (!f) { return; }
    if (f.size > 15 * 1024 * 1024) { T.status($('cj-status'), 'Files up to 15 MB only.', 'error'); return; }
    T.readFile(f).then(function (t) { $('cj-in').value = t; run(); }); this.value = '';
  });
  $('cj-copy').addEventListener('click', function () { if ($('cj-out').value) { T.copy($('cj-out').value, this); } });
  $('cj-dl').addEventListener('click', function () {
    var to = $('cj-to').value, ext = { json: 'json', jsonarr: 'json', ndjson: 'jsonl', sql: 'sql', csv: 'csv', md: 'md' }[to];
    if ($('cj-out').value) { T.download(($('cj-table').value.trim() || 'data') + '.' + ext, $('cj-out').value, { json: 'application/json', jsonarr: 'application/json', ndjson: 'application/x-ndjson', sql: 'application/sql', csv: 'text/csv', md: 'text/markdown' }[to] + ';charset=utf-8'); }
  });
  $('cj-sample').addEventListener('click', function () {
    $('cj-in').value = 'id,product,city,price,in_stock,notes\n1,Desk lamp,Riyadh,24.50,true,\n2,"Chair, oak",London,89,false,"Ships in 2 weeks, not 1"\n3,"Mug ""Hello""",Dubai,7,TRUE,"Line one\nLine two"\n';
    run();
  });
}());
