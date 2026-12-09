/* JSON Schema validator using @cfworker/json-schema (vendor/json-schema.min.js, MIT): drafts 4, 7,
   2019-09 and 2020-12, without eval, so it runs under the site's content security policy. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc, V = window.JSONSchemaValidator;
  function parse(id, label) {
    var s = $(id).value;
    try { return { v: JSON.parse(s) }; }
    catch (e) { var m = /position (\d+)/.exec(e.message), line = m ? s.slice(0, +m[1]).split('\n').length : null; return { err: label + ' isn’t valid JSON' + (line ? ' (line ' + line + ')' : '') + ': ' + e.message }; }
  }
  function draftOf(schema) {
    var d = $('jv-draft').value; if (d !== 'auto') { return d; }
    var s = schema && schema.$schema || '';
    return /draft-04/.test(s) ? '4' : /draft-0[67]/.test(s) ? '7' : /2019-09/.test(s) ? '2019-09' : '2020-12';
  }
  function pointer(p) { return p === '#' || p === '' ? '(root)' : p.replace(/^#/, ''); }
  function run() {
    var out = $('jv-out');
    if (!$('jv-schema').value.trim() || !$('jv-data').value.trim()) { out.innerHTML = ''; return; }
    var s = parse('jv-schema', 'The schema'), d = parse('jv-data', 'The data');
    if (s.err || d.err) { out.innerHTML = '<p class="gt-status error">' + esc(s.err || d.err) + '</p>'; return; }
    var draft = draftOf(s.v), r;
    try { r = new V(s.v, draft, !$('jv-all').checked).validate(d.v); }
    catch (e) { out.innerHTML = '<p class="gt-status error">The schema couldn’t be used: ' + esc(e.message) + '</p>'; return; }
    if (r.valid) { out.innerHTML = '<p class="gt-status ok">Valid against the schema (draft ' + esc(draft) + ').</p>'; return; }
    // the library reports the failing leaf first and its parents after; keep the specific ones
    var errs = r.errors.filter(function (e) { return !/^(properties|items|allOf|\$ref|additionalItems|prefixItems|unevaluatedProperties|dependentSchemas|false)$/.test(e.keyword) || r.errors.length === 1; });
    if (!errs.length) { errs = r.errors; }
    out.innerHTML = '<p class="gt-status error">Not valid: ' + errs.length + ' problem' + (errs.length === 1 ? '' : 's') + ' (draft ' + esc(draft) + ').</p><table class="table jv-table"><thead><tr><th scope="col">Where in the data</th><th scope="col">Rule</th><th scope="col">Problem</th></tr></thead><tbody>' +
      errs.map(function (e) { return '<tr><td><code>' + esc(pointer(e.instanceLocation)) + '</code></td><td><code>' + esc(e.keyword) + '</code><br><small>' + esc(e.keywordLocation) + '</small></td><td>' + esc(e.error) + '</td></tr>'; }).join('') + '</tbody></table>';
  }
  function infer(v) { // a starting point: types, required keys, and array item shape
    if (v === null) { return { type: 'null' }; }
    if (Array.isArray(v)) { return v.length ? { type: 'array', items: infer(v[0]) } : { type: 'array' }; }
    if (typeof v === 'object') { var p = {}; Object.keys(v).forEach(function (k) { p[k] = infer(v[k]); }); return { type: 'object', properties: p, required: Object.keys(v) }; }
    if (typeof v === 'number') { return { type: Number.isInteger(v) ? 'integer' : 'number' }; }
    return { type: typeof v };
  }
  var later = T.debounce(run, 300);
  ['jv-schema', 'jv-data'].forEach(function (id) { $(id).addEventListener('input', later); });
  ['jv-draft', 'jv-all'].forEach(function (id) { $(id).addEventListener('change', run); });
  $('jv-infer').addEventListener('click', function () {
    var d = parse('jv-data', 'The data'); if (d.err) { $('jv-out').innerHTML = '<p class="gt-status error">' + esc(d.err) + '</p>'; return; }
    var s = infer(d.v); s = Object.assign({ $schema: 'https://json-schema.org/draft/2020-12/schema' }, s);
    $('jv-schema').value = JSON.stringify(s, null, 2); run();
  });
  $('jv-sample').addEventListener('click', function () {
    $('jv-schema').value = JSON.stringify({ $schema: 'https://json-schema.org/draft/2020-12/schema', type: 'object', required: ['id', 'title', 'platforms'],
      properties: { id: { type: 'integer', minimum: 1 }, title: { type: 'string', minLength: 1 }, platforms: { type: 'array', minItems: 1, items: { enum: ['android', 'ios', 'web', 'windows', 'macos'] } },
        releaseDate: { type: 'string', pattern: '^\\d{4}-\\d{2}-\\d{2}$' }, rating: { type: 'number', minimum: 0, maximum: 5 } }, additionalProperties: false }, null, 2);
    $('jv-data').value = JSON.stringify({ id: 0, title: 'Notes app', platforms: ['android', 'linux'], releaseDate: '2026-12-6', rating: 4.5, extra: true }, null, 2);
    run();
  });
}());
