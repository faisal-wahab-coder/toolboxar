/* Markdown previewer: marked (GFM) + DOMPurify */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, html = '';
  var SAMPLE = '# Release notes\n\nThe **mobile app** now supports *dark mode*.\n\n## Changes\n\n- [x] Dark theme for all screens\n- [x] Faster start-up\n- [ ] Offline mode\n\n| Platform | Minimum version |\n|---|---|\n| Android | `8.0` |\n| iOS | `15` |\n\n```js\nconst dark = window.matchMedia(\'(prefers-color-scheme: dark)\').matches;\nconsole.log(dark ? \'Dark\' : \'Light\');\n```\n\n> Test on the oldest phone you support.\n\nMore free tools on [Toolboxar](https://toolboxar.com/all-tools/).\n';
  function run() {
    html = DOMPurify.sanitize(marked.parse($('md-in').value, { gfm: true, breaks: $('md-breaks').checked }));
    $('md-out').innerHTML = html;
    // Task-list checkboxes from marked have no label; name them after their item text (accessibility).
    Array.prototype.forEach.call($('md-out').querySelectorAll('li > input[type=checkbox]'), function (cb) {
      cb.setAttribute('aria-label', (cb.parentNode.textContent || '').trim().slice(0, 80) || 'Task item');
    });
    Array.prototype.forEach.call($('md-out').querySelectorAll('a[href^="http"]'), function (a) { a.target = '_blank'; a.rel = 'noopener noreferrer'; });
  }
  $('md-in').addEventListener('input', T.debounce(run, 120));
  $('md-breaks').addEventListener('change', run);
  $('md-sample').addEventListener('click', function () { $('md-in').value = SAMPLE; run(); });
  $('md-copy').addEventListener('click', function () { T.copy(html, this); });
  $('md-dl').addEventListener('click', function () {
    T.download('document.html', '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Document</title>\n</head>\n<body>\n' + html + '\n</body>\n</html>\n', 'text/html');
  });
  $('md-in').value = SAMPLE; run();
}());
