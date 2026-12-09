/* Runs the regex off the main thread so catastrophic backtracking can be stopped. */
self.onmessage = function (e) {
  var d = e.data, out = { matches: [], replaced: null, error: null };
  try {
    var re = new RegExp(d.pattern, d.flags);
    if (re.global || re.sticky) {
      var m, n = 0;
      re.lastIndex = 0;
      while ((m = re.exec(d.text)) !== null && n < 5000) {
        out.matches.push({ index: m.index, text: m[0], groups: Array.prototype.slice.call(m, 1), named: m.groups || null });
        if (m[0] === '') { re.lastIndex++; }
        n++;
        if (!re.global) { break; }
      }
    } else {
      var one = re.exec(d.text);
      if (one) { out.matches.push({ index: one.index, text: one[0], groups: Array.prototype.slice.call(one, 1), named: one.groups || null }); }
    }
    out.replaced = d.text.replace(new RegExp(d.pattern, d.flags), d.replace);
  } catch (err) { out.error = err.message; }
  self.postMessage(out);
};
