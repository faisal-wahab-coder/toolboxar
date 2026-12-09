/* Colour converter: the browser parses any CSS colour (canvas), then we convert from sRGB */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var ctx = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  function parse(str) {
    str = str.trim(); if (!str) { return null; }
    if (window.CSS && CSS.supports && !CSS.supports('color', str)) { return null; }
    ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = '#000'; ctx.fillStyle = str;
    ctx.fillRect(0, 0, 1, 1);
    var d = ctx.getImageData(0, 0, 1, 1).data;
    // read alpha separately (fillRect composites over transparent, so RGB is premultiplied-safe via getImageData)
    return { r: d[0], g: d[1], b: d[2], a: Math.round(d[3] / 255 * 1000) / 1000 };
  }
  function hex2(n) { return ('0' + Math.round(n).toString(16)).slice(-2); }
  function rnd(n, d) { var f = Math.pow(10, d || 0); return Math.round(n * f) / f; }
  function hsl(c) {
    var r = c.r / 255, g = c.g / 255, b = c.b / 255, max = Math.max(r, g, b), min = Math.min(r, g, b), l = (max + min) / 2, h = 0, s = 0, d = max - min;
    if (d) { s = d / (1 - Math.abs(2 * l - 1)); h = max === r ? ((g - b) / d) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; if (h < 0) { h += 360; } }
    return [h, s * 100, l * 100];
  }
  function hsv(c) {
    var r = c.r / 255, g = c.g / 255, b = c.b / 255, max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min;
    return [hsl(c)[0], max ? d / max * 100 : 0, max * 100];
  }
  function lin(u) { u /= 255; return u <= 0.04045 ? u / 12.92 : Math.pow((u + 0.055) / 1.055, 2.4); }
  function oklch(c) {
    var r = lin(c.r), g = lin(c.g), b = lin(c.b);
    var l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    var L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s, B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s;
    var C = Math.sqrt(A * A + B * B), H = Math.atan2(B, A) * 180 / Math.PI; if (H < 0) { H += 360; }
    return [L * 100, C, C < 0.0005 ? 0 : H];
  }
  function lum(c) { return 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b); }
  function ratio(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
  function row(name, v) { return '<tr><th scope="row">' + name + '</th><td><code>' + T.esc(v) + '</code></td><td><button type="button" class="btn btn-outline-primary btn-sm" data-copy-text="' + T.esc(v) + '">Copy</button></td></tr>'; }
  function run() {
    var c = parse($('co-in').value), st = $('co-status');
    if (!c) { T.status(st, 'Not a colour CSS understands.', 'error'); return; }
    T.status(st, '');
    var a = c.a < 1, H = hsl(c), V = hsv(c), O = oklch(c);
    var hex = '#' + hex2(c.r) + hex2(c.g) + hex2(c.b) + (a ? hex2(c.a * 255) : '');
    var k = 1 - Math.max(c.r, c.g, c.b) / 255, cm = k < 1 ? [(1 - c.r / 255 - k) / (1 - k), (1 - c.g / 255 - k) / (1 - k), (1 - c.b / 255 - k) / (1 - k)] : [0, 0, 0];
    var alpha = a ? ' / ' + rnd(c.a, 3) : '';
    $('co-swatch').style.background = hex;
    $('co-pick').value = hex.slice(0, 7);
    $('co-table').tBodies[0].innerHTML = [
      row('HEX', hex.toUpperCase()), row('RGB', 'rgb(' + c.r + ' ' + c.g + ' ' + c.b + alpha + ')'), row('RGB (legacy)', a ? 'rgba(' + c.r + ', ' + c.g + ', ' + c.b + ', ' + rnd(c.a, 3) + ')' : 'rgb(' + c.r + ', ' + c.g + ', ' + c.b + ')'),
      row('HSL', 'hsl(' + rnd(H[0]) + ' ' + rnd(H[1], 1) + '% ' + rnd(H[2], 1) + '%' + alpha + ')'), row('HSV / HSB', rnd(V[0]) + '°, ' + rnd(V[1], 1) + '%, ' + rnd(V[2], 1) + '%'),
      row('HWB', 'hwb(' + rnd(H[0]) + ' ' + rnd(Math.min(c.r, c.g, c.b) / 2.55, 1) + '% ' + rnd(100 - Math.max(c.r, c.g, c.b) / 2.55, 1) + '%' + alpha + ')'),
      row('OKLCH', 'oklch(' + rnd(O[0], 2) + '% ' + rnd(O[1], 4) + ' ' + rnd(O[2], 2) + alpha + ')'),
      row('CMYK (approx.)', cm.concat(k).map(function (x) { return rnd(x * 100) + '%'; }).join(', ')),
      row('Android (ARGB)', '0x' + (hex2(c.a * 255) + hex2(c.r) + hex2(c.g) + hex2(c.b)).toUpperCase()),
      row('Swift', 'Color(red: ' + rnd(c.r / 255, 3) + ', green: ' + rnd(c.g / 255, 3) + ', blue: ' + rnd(c.b / 255, 3) + (a ? ', opacity: ' + rnd(c.a, 3) : '') + ')'),
      row('Flutter', 'Color(0x' + (hex2(c.a * 255) + hex2(c.r) + hex2(c.g) + hex2(c.b)).toUpperCase() + ')')
    ].join('');
    contrast(c);
    T.setParams({ c: $('co-in').value.trim() === '#3f6212' ? '' : $('co-in').value.trim() });
  }
  function grade(r) { return r >= 7 ? 'AAA' : r >= 4.5 ? 'AA' : r >= 3 ? 'AA large text only' : 'Fails'; }
  function card(r, label, bg, fg) { return '<div class="gt-stat" style="background:' + bg + ';color:' + fg + '"><b style="color:' + fg + '">' + rnd(r, 2) + ':1</b><span style="color:' + fg + '">' + label + ' · ' + grade(r) + '</span></div>'; }
  function contrast(c) {
    var hex = '#' + hex2(c.r) + hex2(c.g) + hex2(c.b), bg = parse($('co-bg').value) || { r: 255, g: 255, b: 255 };
    var bgHex = '#' + hex2(bg.r) + hex2(bg.g) + hex2(bg.b);
    $('co-contrast').innerHTML = card(ratio(c, { r: 255, g: 255, b: 255 }), 'on white', '#fff', hex) + card(ratio(c, { r: 0, g: 0, b: 0 }), 'on black', '#000', hex) + card(ratio(c, bg), 'with ' + T.esc($('co-bg').value.trim()), bgHex, hex);
  }
  $('co-in').addEventListener('input', run);
  $('co-bg').addEventListener('input', run);
  $('co-pick').addEventListener('input', function () { $('co-in').value = this.value; run(); });
  var p = T.getParams(); if (p.c) { $('co-in').value = p.c; }
  run();
}());
