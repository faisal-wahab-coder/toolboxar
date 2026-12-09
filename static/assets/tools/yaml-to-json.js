/* YAML <-> JSON with js-yaml (YAML 1.2 core schema) */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, Y = window.jsyaml;
  var input = $('yj-in'), out = $('yj-out'), status = $('yj-status'), dir = 'y2j';
  var SAMPLE = { y2j: 'apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: shop-api\n  labels:\n    app: shop-api\nspec:\n  replicas: 3\n  template:\n    spec:\n      containers:\n        - name: api\n          image: "example/shop-api:1.4.0"\n          ports:\n            - containerPort: 8080\n',
    j2y: '{"name":"shop-app","version":"2.1.0","platforms":["android","ios","web"],"build":{"minify":true,"target":"es2015"}}' };
  function run() {
    var src = input.value;
    if (!src.trim()) { out.value = ''; T.status(status, ''); return; }
    var ind = +$('yj-indent').value;
    try {
      if (dir === 'y2j') {
        var docs = Y.loadAll(src, null, { schema: Y.CORE_SCHEMA });
        out.value = JSON.stringify(docs.length === 1 ? docs[0] : docs, null, ind);
        T.status(status, docs.length > 1 ? docs.length + ' YAML documents converted to a JSON array' : 'Converted', 'ok');
      } else {
        out.value = Y.dump(JSON.parse(src), { indent: ind, lineWidth: 120, noRefs: true });
        T.status(status, 'Converted', 'ok');
      }
    } catch (e) {
      out.value = '';
      T.status(status, (dir === 'y2j' ? 'Invalid YAML: ' : 'Invalid JSON: ') + (e.reason ? e.reason + (e.mark ? ' (line ' + (e.mark.line + 1) + ', column ' + (e.mark.column + 1) + ')' : '') : e.message), 'error');
    }
  }
  function setDir(d) {
    dir = d;
    var tabs = document.querySelectorAll('#yj .gt-tab');
    for (var i = 0; i < tabs.length; i++) { tabs[i].setAttribute('aria-pressed', tabs[i].getAttribute('data-dir') === d ? 'true' : 'false'); }
    $('yj-in-label').textContent = d === 'y2j' ? 'YAML' : 'JSON';
    $('yj-out-label').textContent = d === 'y2j' ? 'JSON' : 'YAML';
    T.setParams({ dir: d === 'y2j' ? '' : d });
    run();
  }
  document.querySelector('#yj .gt-tabs').addEventListener('click', function (e) {
    var b = e.target.closest('.gt-tab'); if (b) { setDir(b.getAttribute('data-dir')); }
  });
  $('yj-swap').addEventListener('click', function () { var v = out.value; if (!v) { return; } setDir(dir === 'y2j' ? 'j2y' : 'y2j'); input.value = v; run(); });
  $('yj-sample').addEventListener('click', function () { input.value = SAMPLE[dir]; run(); });
  $('yj-indent').addEventListener('change', run);
  input.addEventListener('input', T.debounce(run, 250));
  if (T.getParams().dir === 'j2y') { setDir('j2y'); }
}());
