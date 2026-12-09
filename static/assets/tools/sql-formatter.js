/* SQL formatter, using the bundled sql-formatter library (window.sqlFormat) */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var input = $('sq-in'), out = $('sq-out'), status = $('sq-status');
  function run() {
    var src = input.value;
    if (!src.trim()) { out.value = ''; T.status(status, ''); return; }
    var ind = $('sq-indent').value;
    try {
      out.value = window.sqlFormat(src, { language: $('sq-lang').value, keywordCase: $('sq-case').value, tabWidth: ind === 'tab' ? 2 : +ind, useTabs: ind === 'tab' });
      T.status(status, 'Formatted', 'ok');
    } catch (e) {
      out.value = '';
      T.status(status, 'Could not format: ' + e.message.split('\n')[0], 'error');
    }
    T.setParams({ dialect: $('sq-lang').value === 'sql' ? '' : $('sq-lang').value, kw: $('sq-case').value === 'upper' ? '' : $('sq-case').value, indent: ind === '2' ? '' : ind });
  }
  var p = T.getParams();
  if (p.dialect) { $('sq-lang').value = p.dialect; }
  if (p.kw) { $('sq-case').value = p.kw; }
  if (p.indent) { $('sq-indent').value = p.indent; }
  $('sq-format').addEventListener('click', run);
  ['sq-lang', 'sq-case', 'sq-indent'].forEach(function (id) { $(id).addEventListener('change', run); });
  input.addEventListener('input', T.debounce(run, 300));
  $('sq-dl').addEventListener('click', function () { if (out.value) { T.download('query.sql', out.value, 'text/plain'); } });
  $('sq-sample').addEventListener('click', function () {
    input.value = "select u.id, u.name, count(o.id) as orders, sum(o.total) as revenue from users u left join orders o on o.user_id = u.id and o.status in ('paid','shipped') where u.created_at >= '2026-01-01' and u.country = ? group by u.id, u.name having count(o.id) > 2 order by revenue desc limit 20;";
    run();
  });
}());
