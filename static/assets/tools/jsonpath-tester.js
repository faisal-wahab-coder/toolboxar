/* JSONPath tester using jsonpath-plus (vendor/jsonpath.min.js, MIT) with its safe evaluator, so filter
   expressions run without eval or new Function. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, JP = window.JSONPathPlus;
  var SAMPLE = { store: { book: [
    { category: 'reference', author: 'Nigel Rees', title: 'Sayings of the Century', price: 8.95 },
    { category: 'fiction', author: 'Evelyn Waugh', title: 'Sword of Honour', price: 12.99 },
    { category: 'fiction', author: 'Herman Melville', title: 'Moby Dick', isbn: '0-553-21311-3', price: 8.99 },
    { category: 'fiction', author: 'J. R. R. Tolkien', title: 'The Lord of the Rings', isbn: '0-395-19395-8', price: 22.99 }
  ], bicycle: { color: 'red', price: 19.95 } } };
  function run() {
    T.status($('jp-status'), '');
    var q = $('jp-q').value.trim(), data;
    if (!q || !$('jp-json').value.trim()) { $('jp-out').value = ''; $('jp-n').textContent = ''; return; }
    try { data = JSON.parse($('jp-json').value); } catch (e) { T.status($('jp-status'), 'The JSON isn’t valid: ' + e.message, 'error'); return; }
    try {
      var r = JP({ path: q, json: data, resultType: $('jp-res').value, eval: 'safe', wrap: true });
      $('jp-out').value = JSON.stringify(r, null, 2);
      $('jp-n').textContent = '(' + r.length + ' match' + (r.length === 1 ? '' : 'es') + ')';
      T.setParams({ q: q });
    } catch (e) { $('jp-out').value = ''; $('jp-n').textContent = ''; T.status($('jp-status'), 'The expression couldn’t be run: ' + e.message, 'error'); }
  }
  var later = T.debounce(run, 200);
  $('jp-q').addEventListener('input', later); $('jp-json').addEventListener('input', later); $('jp-res').addEventListener('change', run);
  Array.prototype.forEach.call(document.querySelectorAll('.jp-ex .gi-q'), function (b) { b.addEventListener('click', function () { $('jp-q').value = b.getAttribute('data-q'); run(); }); });
  $('jp-sample').addEventListener('click', function () { $('jp-json').value = JSON.stringify(SAMPLE, null, 2); run(); });
  $('jp-copy').addEventListener('click', function () { if ($('jp-out').value) { T.copy($('jp-out').value, this); } });
  var p = T.getParams().q; if (p) { $('jp-q').value = p; }
  $('jp-json').value = JSON.stringify(SAMPLE, null, 2); run();
}());
