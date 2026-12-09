/* JSON -> TypeScript interfaces. Infers a type tree, merges array items, then prints named declarations. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var input = $('ts-in'), out = $('ts-out'), status = $('ts-status');

  function pascal(s) {
    var p = String(s).replace(/[^A-Za-z0-9]+/g, ' ').replace(/([a-z0-9])([A-Z])/g, '$1 $2').trim().split(/\s+/)
      .map(function (w) { return w.charAt(0).toUpperCase() + w.slice(1); }).join('');
    if (!p) { p = 'Item'; }
    return /^[0-9]/.test(p) ? 'T' + p : p;
  }
  function singular(s) {
    if (/ies$/i.test(s)) { return s.replace(/ies$/i, 'y'); }
    if (/(ss|us)$/i.test(s)) { return s; }
    if (/(ches|shes|xes|ses)$/i.test(s)) { return s.replace(/es$/i, ''); }
    if (/s$/i.test(s) && s.length > 3) { return s.replace(/s$/i, ''); }
    return s + 'Item';
  }
  // Shapes: {k:'prim', t:'string'|...} {k:'null'} {k:'arr', of:shape|null} {k:'obj', f:{key:{s:shape,opt:bool}}, n:name} {k:'union', of:[...]}
  function infer(v) {
    if (v === null) { return { k: 'null' }; }
    if (Array.isArray(v)) { return { k: 'arr', of: v.length ? v.map(infer).reduce(merge) : null }; }
    if (typeof v === 'object') {
      var f = {};
      Object.keys(v).forEach(function (key) { f[key] = { s: infer(v[key]), opt: false }; });
      return { k: 'obj', f: f };
    }
    return { k: 'prim', t: typeof v };
  }
  function members(s) { return s.k === 'union' ? s.of : [s]; }
  function same(a, b) { return a.k === b.k && (a.k !== 'prim' || a.t === b.t); }
  function merge(a, b) {
    if (!a) { return b; }
    if (!b) { return a; }
    if (a.k === 'obj' && b.k === 'obj') {
      var f = {};
      Object.keys(a.f).concat(Object.keys(b.f)).forEach(function (key) {
        if (f[key]) { return; }
        var x = a.f[key], y = b.f[key];
        f[key] = x && y ? { s: merge(x.s, y.s), opt: x.opt || y.opt } : { s: (x || y).s, opt: true };
      });
      return { k: 'obj', f: f };
    }
    if (a.k === 'arr' && b.k === 'arr') { return { k: 'arr', of: merge(a.of, b.of) }; }
    var all = members(a).slice();
    members(b).forEach(function (m) {
      var i = all.findIndex(function (x) { return same(x, m) || (x.k === 'obj' && m.k === 'obj') || (x.k === 'arr' && m.k === 'arr'); });
      if (i === -1) { all.push(m); } else { all[i] = all[i].k === m.k && (m.k === 'obj' || m.k === 'arr') ? merge(all[i], m) : all[i]; }
    });
    return all.length === 1 ? all[0] : { k: 'union', of: all };
  }
  function generate(data, root, opts) {
    var decls = [], used = {};
    function uniq(n) { var base = n, i = 2; while (used[n]) { n = base + i++; } used[n] = 1; return n; }
    function typeOf(s, nameHint) {
      if (!s) { return 'unknown'; }
      switch (s.k) {
        case 'null': return 'null';
        case 'prim': return s.t;
        case 'arr': {
          var inner = typeOf(s.of, singular(nameHint));
          return /[|&]/.test(inner) ? '(' + inner + ')[]' : inner + '[]';
        }
        case 'obj': return declare(s, nameHint);
        case 'union': return s.of.map(function (m) { return typeOf(m, nameHint); }).join(' | ');
      }
      return 'unknown';
    }
    function declare(s, nameHint) {
      var name = uniq(pascal(nameHint));
      var slot = decls.length; decls.push('');
      var ro = opts.readonly ? 'readonly ' : '';
      var lines = Object.keys(s.f).map(function (key) {
        var fld = s.f[key];
        var k = /^[A-Za-z_$][A-Za-z0-9_$]*$/.test(key) ? key : JSON.stringify(key);
        return '  ' + ro + k + (fld.opt ? '?' : '') + ': ' + typeOf(fld.s, key) + ';';
      });
      var ex = opts.exp ? 'export ' : '';
      decls[slot] = opts.kind === 'type'
        ? ex + 'type ' + name + ' = {\n' + lines.join('\n') + '\n};'
        : ex + 'interface ' + name + ' {\n' + lines.join('\n') + '\n}';
      return name;
    }
    var shape = infer(data), top = typeOf(shape, root);
    if (shape.k !== 'obj') { decls.unshift((opts.exp ? 'export ' : '') + 'type ' + uniq(pascal(root)) + ' = ' + top + ';'); }
    return decls.filter(Boolean).join('\n\n') + '\n';
  }
  function run() {
    var src = input.value.trim();
    if (!src) { out.value = ''; T.status(status, ''); return; }
    var data;
    try { data = JSON.parse(src); } catch (e) { out.value = ''; T.status(status, 'Invalid JSON: ' + e.message, 'error'); return; }
    out.value = generate(data, $('ts-root').value.trim() || 'Root', { kind: $('ts-kind').value, exp: $('ts-export').checked, readonly: $('ts-readonly').checked });
    T.status(status, (out.value.match(/^(export )?(interface|type) /gm) || []).length + ' declarations generated', 'ok');
  }
  ['ts-root', 'ts-kind', 'ts-export', 'ts-readonly'].forEach(function (id) { $(id).addEventListener('input', run); $(id).addEventListener('change', run); });
  input.addEventListener('input', T.debounce(run, 250));
  $('ts-sample').addEventListener('click', function () {
    $('ts-root').value = 'ProductResponse';
    input.value = JSON.stringify({ page: 1, total_results: 2, products: [{ id: 101, name: 'Desk lamp', image_url: 'https://example.com/lamp.png', in_stock: true, tags: ['lighting', 'home'], shipping: { method: 'standard', tracking_url: 'https://example.com/track' } }, { id: 102, name: 'Oak chair', image_url: null, in_stock: false, tags: [], reviews: [{ date: '2026-12-04T18:00:00Z', title: 'Great' }] }] }, null, 2);
    run();
  });
}());
