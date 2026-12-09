/* Shared HTTP request model and code generators for the API request builder and cURL to code tools.
   request = { method, url, headers: [[name, value]], body: string|null, form: [[name, value, isFile]]|null }
   Plain ES5. */
(function () {
  'use strict';
  var G = window.FWHttp = {};

  function q1(s) { return "'" + String(s).replace(/'/g, "'\\''") + "'"; }              // shell single quotes
  function js(s) { return JSON.stringify(String(s)); }                                     // JS / Kotlin / Swift-ish string
  function py(s) { return JSON.stringify(String(s)); }
  function dart(s) { return "'" + String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\$/g, '\\$').replace(/\n/g, '\\n') + "'"; }
  function swift(s) { return JSON.stringify(String(s)); }
  function kt(s) { return JSON.stringify(String(s)).replace(/\$/g, '\\$'); }
  function hasBody(r) { return r.body !== null && r.body !== undefined && r.body !== '' || (r.form && r.form.length); }
  function header(r, name) {
    for (var i = 0; i < r.headers.length; i++) { if (r.headers[i][0].toLowerCase() === name.toLowerCase()) { return r.headers[i][1]; } }
    return null;
  }
  function isJson(r) { var ct = header(r, 'content-type') || ''; if (/json/i.test(ct)) { return true; } if (ct) { return false; } try { JSON.parse(r.body); return /^\s*[{[]/.test(r.body); } catch (e) { return false; } }
  G.header = header;

  G.curl = function (r) {
    var L = ['curl' + (r.method !== 'GET' || (r.method === 'GET' && hasBody(r)) ? ' -X ' + r.method : '') + ' ' + q1(r.url)];
    r.headers.forEach(function (h) { L.push('  -H ' + q1(h[0] + ': ' + h[1])); });
    if (r.form && r.form.length) { r.form.forEach(function (f) { L.push('  -F ' + q1(f[0] + '=' + (f[2] ? '@' : '') + f[1])); }); }
    else if (hasBody(r)) { L.push('  --data-raw ' + q1(r.body)); }
    return L.join(' \\\n');
  };

  G.fetch = function (r) {
    var o = ['  method: ' + js(r.method)];
    var hs = r.headers.filter(function (h) { return !(r.form && /^content-type$/i.test(h[0])); });
    if (hs.length) { o.push('  headers: {\n' + hs.map(function (h) { return '    ' + js(h[0]) + ': ' + js(h[1]); }).join(',\n') + '\n  }'); }
    var pre = '';
    if (r.form && r.form.length) {
      pre = 'const form = new FormData();\n' + r.form.map(function (f) { return f[2] ? 'form.append(' + js(f[0]) + ', fileInput.files[0]); // file: ' + f[1] : 'form.append(' + js(f[0]) + ', ' + js(f[1]) + ');'; }).join('\n') + '\n\n';
      o.push('  body: form');
    } else if (hasBody(r)) {
      o.push('  body: ' + (isJson(r) ? 'JSON.stringify(' + JSON.stringify(JSON.parse(r.body), null, 2).replace(/\n/g, '\n  ') + ')' : js(r.body)));
    }
    return pre + 'const response = await fetch(' + js(r.url) + ', {\n' + o.join(',\n') + '\n});\n\nif (!response.ok) {\n  throw new Error(`HTTP ${response.status}`);\n}\nconst data = await response.' + (/json/i.test(header(r, 'accept') || 'json') ? 'json' : 'text') + '();';
  };

  G.python = function (r) {
    var L = ['import requests', ''];
    var hs = r.headers.filter(function (h) { return !(r.form && /^content-type$/i.test(h[0])) && !(isJson(r) && /^content-type$/i.test(h[0]) && /^application\/json/i.test(h[1])); });
    if (hs.length) { L.push('headers = {\n' + hs.map(function (h) { return '    ' + py(h[0]) + ': ' + py(h[1]) + ','; }).join('\n') + '\n}'); }
    var args = [py(r.url)];
    if (hs.length) { args.push('headers=headers'); }
    if (r.form && r.form.length) {
      var files = r.form.filter(function (f) { return f[2]; }), data = r.form.filter(function (f) { return !f[2]; });
      if (data.length) { L.push('data = {\n' + data.map(function (f) { return '    ' + py(f[0]) + ': ' + py(f[1]) + ','; }).join('\n') + '\n}'); args.push('data=data'); }
      if (files.length) { L.push('files = {\n' + files.map(function (f) { return '    ' + py(f[0]) + ': open(' + py(f[1]) + ', "rb"),'; }).join('\n') + '\n}'); args.push('files=files'); }
    } else if (hasBody(r)) {
      if (isJson(r)) { L.push('payload = ' + toPython(JSON.parse(r.body), 0)); args.push('json=payload'); }
      else { L.push('data = ' + py(r.body)); args.push('data=data'); }
    }
    L.push('');
    L.push('response = requests.request(' + py(r.method) + ', ' + args.join(', ') + ', timeout=30)');
    L.push('response.raise_for_status()');
    L.push('print(response.' + (/json/i.test(header(r, 'accept') || '') ? 'json()' : 'text') + ')');
    return L.join('\n');
  };
  function toPython(v, d) {
    var pad = new Array(d + 2).join('    '), end = new Array(d + 1).join('    ');
    if (v === null) { return 'None'; }
    if (v === true) { return 'True'; }
    if (v === false) { return 'False'; }
    if (Array.isArray(v)) { return v.length ? '[\n' + v.map(function (x) { return pad + toPython(x, d + 1); }).join(',\n') + ',\n' + end + ']' : '[]'; }
    if (typeof v === 'object') { var k = Object.keys(v); return k.length ? '{\n' + k.map(function (x) { return pad + py(x) + ': ' + toPython(v[x], d + 1); }).join(',\n') + ',\n' + end + '}' : '{}'; }
    return typeof v === 'string' ? py(v) : String(v);
  }

  G.dart = function (r) {
    var L = ["import 'dart:convert';", "import 'package:http/http.dart' as http;", ''];
    var hs = r.headers;
    if (r.form && r.form.length) {
      L.push('final request = http.MultipartRequest(' + dart(r.method) + ', Uri.parse(' + dart(r.url) + '));');
      hs.filter(function (h) { return !/^content-type$/i.test(h[0]); }).forEach(function (h) { L.push('request.headers[' + dart(h[0]) + '] = ' + dart(h[1]) + ';'); });
      r.form.forEach(function (f) { L.push(f[2] ? 'request.files.add(await http.MultipartFile.fromPath(' + dart(f[0]) + ', ' + dart(f[1]) + '));' : 'request.fields[' + dart(f[0]) + '] = ' + dart(f[1]) + ';'); });
      L.push('final response = await http.Response.fromStream(await request.send());');
    } else {
      L.push('final request = http.Request(' + dart(r.method) + ', Uri.parse(' + dart(r.url) + '));');
      if (hs.length) { L.push('request.headers.addAll({\n' + hs.map(function (h) { return '  ' + dart(h[0]) + ': ' + dart(h[1]) + ','; }).join('\n') + '\n});'); }
      if (hasBody(r)) { L.push(isJson(r) ? 'request.body = jsonEncode(' + toDart(JSON.parse(r.body), 0) + ');' : 'request.body = ' + dart(r.body) + ';'); }
      L.push('final response = await http.Response.fromStream(await request.send());');
    }
    L.push('');
    L.push('if (response.statusCode >= 200 && response.statusCode < 300) {');
    L.push('  final data = ' + (/json/i.test(header(r, 'accept') || '') || isJsonGuess(r) ? 'jsonDecode(response.body)' : 'response.body') + ';');
    L.push('  print(data);');
    L.push('} else {');
    L.push("  throw Exception('HTTP ${response.statusCode}');");
    L.push('}');
    return L.join('\n');
  }
  function isJsonGuess(r) { return /json/i.test(header(r, 'accept') || '') || (hasBody(r) && !r.form && isJson(r)); }
  function toDart(v, d) {
    var pad = new Array(d + 2).join('  '), end = new Array(d + 1).join('  ');
    if (v === null) { return 'null'; }
    if (Array.isArray(v)) { return v.length ? '[\n' + v.map(function (x) { return pad + toDart(x, d + 1); }).join(',\n') + ',\n' + end + ']' : '[]'; }
    if (typeof v === 'object') { var k = Object.keys(v); return k.length ? '{\n' + k.map(function (x) { return pad + dart(x) + ': ' + toDart(v[x], d + 1); }).join(',\n') + ',\n' + end + '}' : '<String, dynamic>{}'; }
    return typeof v === 'string' ? dart(v) : String(v);
  }

  G.swift = function (r) {
    var L = ['import Foundation', '', 'var request = URLRequest(url: URL(string: ' + swift(r.url) + ')!)', 'request.httpMethod = ' + swift(r.method)];
    var form = r.form && r.form.length;
    r.headers.forEach(function (h) { if (!(form && /^content-type$/i.test(h[0]))) { L.push('request.setValue(' + swift(h[1]) + ', forHTTPHeaderField: ' + swift(h[0]) + ')'); } });
    if (form) {
      L.push('', 'let boundary = "Boundary-\\(UUID().uuidString)"', 'request.setValue("multipart/form-data; boundary=\\(boundary)", forHTTPHeaderField: "Content-Type")', 'var body = Data()');
      r.form.forEach(function (f) {
        if (f[2]) {
          L.push('// file field ' + swift(f[0]) + ': ' + f[1]);
          L.push('body.append("--\\(boundary)\\r\\nContent-Disposition: form-data; name=\\"' + f[0].replace(/"/g, '') + '\\"; filename=\\"' + f[1].split('/').pop().replace(/"/g, '') + '\\"\\r\\n\\r\\n".data(using: .utf8)!)');
          L.push('body.append(try Data(contentsOf: URL(fileURLWithPath: ' + swift(f[1]) + ')))');
          L.push('body.append("\\r\\n".data(using: .utf8)!)');
        } else {
          L.push('body.append("--\\(boundary)\\r\\nContent-Disposition: form-data; name=\\"' + f[0].replace(/"/g, '') + '\\"\\r\\n\\r\\n' + String(f[1]).replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '\\r\\n".data(using: .utf8)!)');
        }
      });
      L.push('body.append("--\\(boundary)--\\r\\n".data(using: .utf8)!)', 'request.httpBody = body');
    } else if (hasBody(r)) {
      L.push('request.httpBody = ' + swift(r.body) + '.data(using: .utf8)');
    }
    L.push('', 'let (data, response) = try await URLSession.shared.data(for: request)', 'guard let http = response as? HTTPURLResponse, (200..<300).contains(http.statusCode) else {', '    throw URLError(.badServerResponse)', '}', 'print(String(decoding: data, as: UTF8.self))');
    return L.join('\n');
  };

  G.kotlin = function (r) {
    var L = ['import okhttp3.MediaType.Companion.toMediaType', 'import okhttp3.MultipartBody', 'import okhttp3.OkHttpClient', 'import okhttp3.Request', 'import okhttp3.RequestBody.Companion.asRequestBody', 'import okhttp3.RequestBody.Companion.toRequestBody', 'import java.io.File', '', 'val client = OkHttpClient()', ''];
    var bodyExpr = 'null';
    if (r.form && r.form.length) {
      L.push('val body = MultipartBody.Builder()', '    .setType(MultipartBody.FORM)');
      r.form.forEach(function (f) {
        L.push(f[2] ? '    .addFormDataPart(' + kt(f[0]) + ', ' + kt(f[1].split('/').pop()) + ', File(' + kt(f[1]) + ').asRequestBody())' : '    .addFormDataPart(' + kt(f[0]) + ', ' + kt(f[1]) + ')');
      });
      L.push('    .build()', ''); bodyExpr = 'body';
    } else if (hasBody(r)) {
      L.push('val body = ' + kt(r.body) + '\n    .toRequestBody(' + kt(header(r, 'content-type') || (isJson(r) ? 'application/json' : 'text/plain')) + '.toMediaType())', '');
      bodyExpr = 'body';
    }
    L.push('val request = Request.Builder()', '    .url(' + kt(r.url) + ')');
    r.headers.forEach(function (h) { if (!(/^content-type$/i.test(h[0]) && bodyExpr !== 'null')) { L.push('    .header(' + kt(h[0]) + ', ' + kt(h[1]) + ')'); } });
    L.push('    .method(' + kt(r.method) + ', ' + bodyExpr + ')', '    .build()', '', 'client.newCall(request).execute().use { response ->', '    check(response.isSuccessful) { "HTTP ${response.code}" }', '    println(response.body?.string())', '}');
    var code = L.join('\n');
    // drop imports that the snippet doesn't use
    if (!/MultipartBody\.Builder/.test(code)) { code = code.replace('import okhttp3.MultipartBody\n', '').replace('import okhttp3.RequestBody.Companion.asRequestBody\n', '').replace('import java.io.File\n', ''); }
    if (!/toRequestBody|toMediaType/.test(code.replace(/^import.*$/gm, ''))) { code = code.replace('import okhttp3.MediaType.Companion.toMediaType\n', '').replace('import okhttp3.RequestBody.Companion.toRequestBody\n', ''); }
    return code;
  };

  G.LANGS = [['curl', 'cURL'], ['fetch', 'JavaScript fetch'], ['python', 'Python requests'], ['dart', 'Dart http (Flutter)'], ['swift', 'Swift URLSession'], ['kotlin', 'Kotlin OkHttp']];
  G.generate = function (r, lang) { return G[lang](r); };
}());
