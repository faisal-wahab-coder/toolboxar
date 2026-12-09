/* XML formatter: parse with DOMParser, then serialise with indentation */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$;
  var input = $('xf-in'), out = $('xf-out'), status = $('xf-status');
  function attrs(el) {
    var s = '';
    for (var i = 0; i < el.attributes.length; i++) {
      var a = el.attributes[i];
      s += ' ' + a.name + '="' + a.value.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;') + '"';
    }
    return s;
  }
  function text(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function ser(node, depth, ind, nl, keepComments) {
    var pad = nl ? new Array(depth + 1).join(ind) : '';
    switch (node.nodeType) {
      case 1: {
        var kids = Array.prototype.filter.call(node.childNodes, function (c) {
          return !(c.nodeType === 3 && !c.nodeValue.trim()) && !(c.nodeType === 8 && !keepComments);
        });
        var open = '<' + node.nodeName + attrs(node);
        if (!kids.length) { return pad + open + '/>'; }
        var onlyText = kids.every(function (c) { return c.nodeType === 3 || c.nodeType === 4; });
        if (onlyText) {
          return pad + open + '>' + kids.map(function (c) { return c.nodeType === 4 ? '<![CDATA[' + c.nodeValue + ']]>' : text(c.nodeValue.trim()); }).join('') + '</' + node.nodeName + '>';
        }
        return pad + open + '>' + nl + kids.map(function (c) { return ser(c, depth + 1, ind, nl, keepComments); }).join(nl) + nl + pad + '</' + node.nodeName + '>';
      }
      case 3: return pad + text(node.nodeValue.trim());
      case 4: return pad + '<![CDATA[' + node.nodeValue + ']]>';
      case 7: return pad + '<?' + node.target + ' ' + node.data + '?>';
      case 8: return pad + '<!--' + node.nodeValue + '-->';
      case 10: return '<!DOCTYPE ' + node.name + (node.publicId ? ' PUBLIC "' + node.publicId + '"' : '') + (node.systemId ? (node.publicId ? ' ' : ' SYSTEM ') + '"' + node.systemId + '"' : '') + '>';
    }
    return '';
  }
  function run(minify) {
    var src = input.value.trim();
    if (!src) { out.value = ''; T.status(status, ''); return; }
    var doc = new DOMParser().parseFromString(src, 'application/xml');
    var err = doc.getElementsByTagName('parsererror')[0];
    if (err) {
      out.value = '';
      T.status(status, 'Not well-formed: ' + err.textContent.replace(/\s+/g, ' ').replace(/^This page contains the following errors:\s*/i, '').replace(/Below is a rendering.*$/i, '').trim(), 'error');
      return;
    }
    var indSel = $('xf-indent').value, ind = indSel === 'tab' ? '\t' : new Array(+indSel + 1).join(' ');
    var nl = minify ? '' : '\n', keep = $('xf-comments').checked;
    var decl = /^<\?xml[^?]*\?>/.exec(src);
    var parts = Array.prototype.map.call(doc.childNodes, function (n) { return ser(n, 0, ind, nl, keep); }).filter(Boolean);
    out.value = (decl ? decl[0] + nl : '') + parts.join(nl);
    T.status(status, 'Well-formed XML · ' + T.formatBytes(T.utf8.encode(out.value).length), 'ok');
  }
  $('xf-format').addEventListener('click', function () { run(false); });
  $('xf-minify').addEventListener('click', function () { run(true); });
  $('xf-dl').addEventListener('click', function () { if (out.value) { T.download('formatted.xml', out.value, 'application/xml'); } });
  $('xf-sample').addEventListener('click', function () {
    input.value = '<?xml version="1.0" encoding="UTF-8"?><catalog><!-- products --><product id="1" category="lighting"><name>Desk lamp</name><prices><price currency="USD">24.50</price><price currency="EUR">22.90</price></prices></product><product id="2" category="furniture"><name><![CDATA[Table & chairs]]></name></product></catalog>';
    run(false);
  });
  input.addEventListener('paste', function () { setTimeout(function () { run(false); }, 0); });
}());
