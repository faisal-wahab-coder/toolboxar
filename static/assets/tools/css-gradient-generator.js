/* CSS gradient generator */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var stops = [['#111111', 0], ['#a3e635', 100]];
  function drawStops() {
    $('gr-stops').innerHTML = stops.map(function (s, i) {
      return '<div class="gt-row" data-i="' + i + '" style="margin-bottom:8px"><input type="color" value="' + s[0] + '" aria-label="Stop ' + (i + 1) + ' colour">' +
        '<input class="form-control gt-kbd" value="' + s[0] + '" aria-label="Stop ' + (i + 1) + ' colour value" style="max-width:120px" spellcheck="false">' +
        '<div class="gt-field grow"><input type="range" min="0" max="100" value="' + s[1] + '" aria-label="Stop ' + (i + 1) + ' position"></div><code style="min-width:44px">' + s[1] + '%</code>' +
        (stops.length > 2 ? '<button type="button" class="gt-x" aria-label="Remove stop ' + (i + 1) + '">×</button>' : '') + '</div>';
    }).join('');
  }
  function css() {
    var type = $('gr-type').value, space = $('gr-space').value, rep = $('gr-repeat').checked ? 'repeating-' : '';
    var list = stops.slice().sort(function (a, b) { return a[1] - b[1]; }).map(function (s) { return s[0] + ' ' + s[1] + '%'; }).join(', ');
    var head = type === 'linear' ? $('gr-angle').value + 'deg' : type === 'radial' ? $('gr-shape').value + ' at ' + $('gr-pos').value : 'from ' + $('gr-angle').value + 'deg at ' + $('gr-pos').value;
    if (space) { head += ' in ' + space; }
    return rep + type + '-gradient(' + head + ', ' + list + ')';
  }
  function render() {
    var type = $('gr-type').value, g = css(), fallback = css().replace(/ in ok(lch|lab)/, '');
    $('gr-angle-v').textContent = $('gr-angle').value;
    $('gr-angle-f').hidden = type === 'radial';
    $('gr-shape-f').hidden = type !== 'radial';
    $('gr-pos-f').hidden = type === 'linear';
    var el = $('gr-preview'); el.style.background = fallback; el.style.background = g;
    $('gr-css').textContent = (g !== fallback ? 'background: ' + fallback + ';\n' : '') + 'background: ' + g + ';';
  }
  $('gr-stops').addEventListener('input', function (e) {
    var rowEl = e.target.closest('[data-i]'); if (!rowEl) { return; }
    var i = +rowEl.getAttribute('data-i'), ins = rowEl.querySelectorAll('input');
    if (e.target === ins[0]) { stops[i][0] = ins[0].value; ins[1].value = ins[0].value; }
    if (e.target === ins[1] && /^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(ins[1].value)) { stops[i][0] = ins[1].value; ins[0].value = ins[1].value.length === 4 ? '#' + ins[1].value.slice(1).replace(/./g, '$&$&') : ins[1].value; }
    if (e.target === ins[2]) { stops[i][1] = +ins[2].value; rowEl.querySelector('code').textContent = ins[2].value + '%'; }
    render();
  });
  $('gr-stops').addEventListener('click', function (e) { var x = e.target.closest('.gt-x'); if (x) { stops.splice(+x.parentNode.getAttribute('data-i'), 1); drawStops(); render(); } });
  $('gr-add').addEventListener('click', function () { stops.push(['#f0a500', 50]); drawStops(); render(); });
  $('gr-random').addEventListener('click', function () {
    var h = Math.floor(Math.random() * 360), n = 2 + Math.floor(Math.random() * 2);
    stops = []; for (var i = 0; i < n; i++) { stops.push([hslHex((h + i * (40 + Math.random() * 80)) % 360, 70 + Math.random() * 25, 40 + Math.random() * 25), Math.round(i * 100 / (n - 1))]); }
    $('gr-angle').value = Math.floor(Math.random() * 360); drawStops(); render();
  });
  function hslHex(h, s, l) {
    s /= 100; l /= 100;
    var f = function (n) { var k = (n + h / 30) % 12, c = l - s * Math.min(l, 1 - l) * Math.max(-1, Math.min(k - 3, 9 - k, 1)); return ('0' + Math.round(c * 255).toString(16)).slice(-2); };
    return '#' + f(0) + f(8) + f(4);
  }
  ['gr-type', 'gr-angle', 'gr-shape', 'gr-pos', 'gr-space', 'gr-repeat'].forEach(function (id) { $(id).addEventListener('input', render); $(id).addEventListener('change', render); });
  drawStops(); render();
}());
