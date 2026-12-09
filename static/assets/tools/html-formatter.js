/* HTML formatter (js-beautify) and a basic minifier */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  function format() {
    var src = $('hf-in').value; if (!src.trim()) { $('hf-out').value = ''; return; }
    var ind = $('hf-indent').value;
    $('hf-out').value = window.beautifier.html(src, {
      indent_size: ind === 'tab' ? 1 : +ind, indent_with_tabs: ind === 'tab', indent_char: ind === 'tab' ? '\t' : ' ',
      wrap_line_length: 120, wrap_attributes: $('hf-wrap').value, end_with_newline: true, indent_inner_html: false,
      extra_liners: [], js: { indent_size: ind === 'tab' ? 1 : +ind }, css: { indent_size: ind === 'tab' ? 1 : +ind }
    });
    report();
  }
  function minify() {
    var src = $('hf-in').value; if (!src.trim()) { $('hf-out').value = ''; return; }
    var keep = [];
    var s = src.replace(/<(pre|textarea|script|style)\b[\s\S]*?<\/\1>/gi, function (m) { keep.push(m); return '\u0000' + (keep.length - 1) + '\u0000'; });
    s = s.replace(/<!--(?!\[if)[\s\S]*?-->/g, '').replace(/>\s+</g, '><').replace(/\s{2,}/g, ' ').trim();
    $('hf-out').value = s.replace(/\u0000(\d+)\u0000/g, function (m, i) { return keep[+i]; });
    report();
  }
  function report() { T.status($('hf-status'), T.formatBytes(T.utf8.encode($('hf-in').value).length) + ' → ' + T.formatBytes(T.utf8.encode($('hf-out').value).length), 'ok'); }
  $('hf-format').addEventListener('click', format);
  $('hf-minify').addEventListener('click', minify);
  $('hf-in').addEventListener('paste', function () { setTimeout(format, 0); });
  ['hf-indent', 'hf-wrap'].forEach(function (id) { $(id).addEventListener('change', format); });
  $('hf-dl').addEventListener('click', function () { if ($('hf-out').value) { T.download('formatted.html', $('hf-out').value, 'text/html'); } });
  $('hf-sample').addEventListener('click', function () {
    $('hf-in').value = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Shop</title><style>body{margin:0;background:#fff}.row{display:flex;gap:24px}</style></head><body><!-- home page --><main id="home"><h1 class="title">Featured</h1><div class="row"><a href="/p/1" class="card" data-id="1"><img src="1.jpg" alt="Desk lamp"></a><a href="/p/2" class="card" data-id="2"><img src="2.jpg" alt="Oak chair"></a></div></main><script>document.querySelector(".card").addEventListener("click",function(){console.log("open")})</script></body></html>';
    format();
  });
}());
