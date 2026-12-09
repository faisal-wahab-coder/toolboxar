/* Lorem ipsum generator */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var W = 'lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud exercitation ullamco laboris nisi aliquip ex ea commodo consequat duis aute irure in reprehenderit voluptate velit esse cillum fugiat nulla pariatur excepteur sint occaecat cupidatat non proident sunt culpa qui officia deserunt mollit anim id est laborum curabitur pretium tincidunt lacus nulla gravida orci a odio nullam varius turpis et commodo pharetra est eros bibendum elit nec luctus magna felis sollicitudin mauris integer congue tellus vitae dictum aliquam praesent semper mi ac mattis viverra'.split(' ');
  var CLASSIC = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.';
  function r(n) { return Math.floor(Math.random() * n); }
  function sentence() {
    var n = 6 + r(10), w = [];
    for (var i = 0; i < n; i++) { w.push(W[r(W.length)]); }
    if (n > 9) { w[3 + r(n - 6)] += ','; }
    var s = w.join(' ');
    return s.charAt(0).toUpperCase() + s.slice(1) + '.';
  }
  function paragraph() { var n = 4 + r(4), s = []; for (var i = 0; i < n; i++) { s.push(sentence()); } return s.join(' '); }
  function gen() {
    var n = Math.max(1, Math.min(100, +$('li-n').value || 1)), unit = $('li-unit').value, classic = $('li-classic').checked, out;
    if (unit === 'w') {
      var w = classic ? CLASSIC.replace(/[,.]/g, '').toLowerCase().split(' ') : [];
      while (w.length < n) { w.push(W[r(W.length)]); }
      w = w.slice(0, n); w[0] = w[0].charAt(0).toUpperCase() + w[0].slice(1);
      out = [w.join(' ') + '.'];
    } else if (unit === 's') {
      var s = classic ? [CLASSIC] : []; while (s.length < n) { s.push(sentence()); }
      out = [s.slice(0, n).join(' ')];
    } else {
      out = []; for (var i = 0; i < n; i++) { out.push(paragraph()); }
      if (classic) { out[0] = CLASSIC + ' ' + out[0]; }
    }
    $('li-out').value = $('li-html').checked ? out.map(function (p) { return '<p>' + p + '</p>'; }).join('\n\n') : out.join('\n\n');
    var text = out.join(' ');
    $('li-count').textContent = text.split(/\s+/).length + ' words · ' + text.length + ' characters';
  }
  ['li-n', 'li-unit', 'li-classic', 'li-html'].forEach(function (id) { $(id).addEventListener('change', gen); });
  $('li-gen').addEventListener('click', gen);
  gen();
}());
