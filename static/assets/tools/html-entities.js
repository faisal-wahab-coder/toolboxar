/* HTML entity encoder/decoder. Decoding uses the browser's HTML parser (DOMParser), which is inert: no scripts run. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, mode = 'enc';
  var NAMED = { '&': 'amp', '<': 'lt', '>': 'gt', '"': 'quot', "'": '#39', ' ': 'nbsp', '©': 'copy', '®': 'reg', '™': 'trade', '€': 'euro', '£': 'pound', '¥': 'yen', '¢': 'cent', '§': 'sect', '°': 'deg', '±': 'plusmn', '×': 'times', '÷': 'divide', '–': 'ndash', '—': 'mdash', '‘': 'lsquo', '’': 'rsquo', '“': 'ldquo', '”': 'rdquo', '…': 'hellip', '•': 'bull', '→': 'rarr', '←': 'larr', '↑': 'uarr', '↓': 'darr', 'é': 'eacute', 'è': 'egrave', 'ê': 'ecirc', 'ë': 'euml', 'á': 'aacute', 'à': 'agrave', 'â': 'acirc', 'ä': 'auml', 'ã': 'atilde', 'å': 'aring', 'ç': 'ccedil', 'í': 'iacute', 'ì': 'igrave', 'î': 'icirc', 'ï': 'iuml', 'ñ': 'ntilde', 'ó': 'oacute', 'ò': 'ograve', 'ô': 'ocirc', 'ö': 'ouml', 'õ': 'otilde', 'ø': 'oslash', 'ú': 'uacute', 'ù': 'ugrave', 'û': 'ucirc', 'ü': 'uuml', 'ý': 'yacute', 'ß': 'szlig', 'É': 'Eacute', 'À': 'Agrave', 'Ç': 'Ccedil', 'Ñ': 'Ntilde', 'Ö': 'Ouml', 'Ü': 'Uuml', 'Ä': 'Auml', '¿': 'iquest', '¡': 'iexcl', '«': 'laquo', '»': 'raquo', '¼': 'frac14', '½': 'frac12', '¾': 'frac34', '¹': 'sup1', '²': 'sup2', '³': 'sup3', 'µ': 'micro', '¶': 'para', '·': 'middot' };
  function enc(text) {
    var scope = $('he-scope').value, style = $('he-style').value;
    return Array.from(text).map(function (ch) {
      var cp = ch.codePointAt(0);
      var must = '&<>"\''.indexOf(ch) !== -1 || (scope === 'nonascii' && cp > 126) || (scope === 'all' && !/[A-Za-z0-9]/.test(ch) && ch !== '\n' && ch !== '\r');
      if (!must) { return ch; }
      if (style === 'named' && NAMED[ch]) { return '&' + NAMED[ch] + ';'; }
      return style === 'hex' ? '&#x' + cp.toString(16).toUpperCase() + ';' : '&#' + cp + ';';
    }).join('');
  }
  function dec(html) {
    var doc = new DOMParser().parseFromString('<!doctype html><body><textarea>' + html.replace(/<\/textarea/gi, '&lt;/textarea') + '</textarea>', 'text/html');
    return doc.querySelector('textarea').value;
  }
  function run() { $('he-out').value = mode === 'enc' ? enc($('he-in').value) : dec($('he-in').value); }
  document.querySelector('#he .gt-tabs').addEventListener('click', function (e) {
    var b = e.target.closest('.gt-tab'); if (!b || b.getAttribute('data-mode') === mode) { return; }
    mode = b.getAttribute('data-mode');
    var tabs = document.querySelectorAll('#he .gt-tab');
    for (var i = 0; i < tabs.length; i++) { tabs[i].setAttribute('aria-pressed', tabs[i] === b ? 'true' : 'false'); }
    $('he-in-label').textContent = mode === 'enc' ? 'Text' : 'HTML with entities';
    $('he-out-label').textContent = mode === 'enc' ? 'HTML' : 'Text';
    $('he-opts').hidden = $('he-style-f').hidden = mode === 'dec';
    $('he-in').value = $('he-out').value; run();
  });
  ['he-in', 'he-scope', 'he-style'].forEach(function (id) { $(id).addEventListener('input', run); $(id).addEventListener('change', run); });
}());
