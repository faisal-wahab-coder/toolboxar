/* QR code scanner: reads QR Code (Model 1 and 2), Micro QR and rMQR, and optionally other barcodes,
   from the camera or an image, using zxing-wasm (vendor/zxing-reader.js + zxing_reader.wasm, MIT;
   built from zxing-cpp, Apache-2.0). Everything runs on the device; nothing is uploaded. */
(function () {
  'use strict';
  var T = window.FWTools, $ = T.$, esc = T.esc, Z = window.ZXingWASM;
  var QR = ['QRCode', 'MicroQRCode', 'RMQRCode'];
  var NAMES = { QRCode: 'QR Code', QRCodeModel1: 'QR Code (Model 1)', QRCodeModel2: 'QR Code', MicroQRCode: 'Micro QR', RMQRCode: 'rMQR (rectangular Micro QR)',
    DataMatrix: 'Data Matrix', PDF417: 'PDF417', MicroPDF417: 'MicroPDF417', Aztec: 'Aztec', MaxiCode: 'MaxiCode', EAN13: 'EAN-13', EAN8: 'EAN-8',
    UPCA: 'UPC-A', UPCE: 'UPC-E', Code128: 'Code 128', Code39: 'Code 39', Code93: 'Code 93', Codabar: 'Codabar', ITF: 'ITF', DataBar: 'GS1 DataBar', DXFilmEdge: 'DX film edge' };
  var stream = null, scanning = false, busy = false, seen = {}, count = 0, parts = {};

  Z.prepareZXingModule({ overrides: { locateFile: function (path, prefix) { return /\.wasm$/.test(path) ? '/assets/tools/vendor/' + path : prefix + path; } }, fireImmediately: true })
    .catch(function () { T.status($('qs-status'), 'The scanner engine could not load. Reload the page; if it keeps failing, the browser may block WebAssembly.', 'error'); });

  function opts(still) {
    return { formats: $('qs-all').checked ? [] : QR, tryHarder: true, tryRotate: true, tryInvert: true, tryDownscale: true, tryDenoise: !!still, maxNumberOfSymbols: still ? 255 : 4 };
  }

  // ---------- reading what a code says ----------
  function kv(rows) {
    return '<dl class="qs-kv">' + rows.filter(function (r) { return r[1]; }).map(function (r) { return '<dt>' + esc(r[0]) + '</dt><dd>' + r[1] + '</dd>'; }).join('') + '</dl>';
  }
  function t(s) { return esc(s); }
  function unesc(s) { return s.replace(/\\([\;,:"])/g, '$1'); }
  function fields(body) { // "K:v;K2:v2;" with backslash escapes, as in WIFI: and MECARD:
    var out = {}, re = /([A-Z]+):((?:\\.|[^;])*);/gi, m;
    while ((m = re.exec(body))) { var k = m[1].toUpperCase(); out[k] = out[k] ? out[k] + ', ' + unesc(m[2]) : unesc(m[2]); }
    return out;
  }
  function linkOut(url) {
    return '<a href="' + esc(url) + '" target="_blank" rel="noopener noreferrer nofollow">' + esc(url) + '</a>';
  }
  function vcardLines(s) { // unfold and split vCard lines into [name, value]
    return s.replace(/\r?\n[ \t]/g, '').split(/\r?\n/).map(function (l) {
      var i = l.indexOf(':'); if (i < 0) { return null; }
      return [l.slice(0, i).split(';')[0].toUpperCase(), l.slice(i + 1).replace(/\\n/gi, ' ').replace(/\\([,;\\])/g, '$1')];
    }).filter(Boolean);
  }
  function describe(text) { // -> {kind, html}
    var s = text, low = s.toLowerCase(), m;
    if (/^https?:\/\//i.test(s)) {
      var host = ''; try { host = new URL(s).hostname; } catch (e) { /* not a full URL */ }
      var warn = [];
      if (/^http:/i.test(s)) { warn.push('not HTTPS'); }
      if (/^\d+\.\d+\.\d+\.\d+$/.test(host)) { warn.push('an IP address, not a name'); }
      if (/xn--/.test(host)) { warn.push('an international domain name (check the letters carefully)'); }
      return { kind: 'Web link', html: kv([['Site', '<b>' + t(host) + '</b>'], ['Link', linkOut(s)]]) +
        '<p class="qs-note">Check the site name before you open it. QR codes on posters and parking meters are sometimes stickers placed over the real one.' + (warn.length ? ' This link is ' + warn.join(', and ') + '.' : '') + '</p>' };
    }
    if (/^wifi:/i.test(s)) {
      var w = fields(s.slice(5));
      return { kind: 'Wi-Fi network', html: kv([['Network (SSID)', t(w.S || '')], ['Security', t(w.T || 'none')], ['Password', w.P ? '<code>' + t(w.P) + '</code>' : ''], ['Hidden', w.H && /true/i.test(w.H) ? 'yes' : '']]) };
    }
    if (/^begin:vcard/i.test(s)) {
      var rows = vcardLines(s).filter(function (r) { return /^(FN|N|ORG|TITLE|TEL|EMAIL|URL|ADR|NOTE)$/.test(r[0]); });
      var label = { FN: 'Name', N: 'Name parts', ORG: 'Organisation', TITLE: 'Job title', TEL: 'Phone', EMAIL: 'Email', URL: 'Website', ADR: 'Address', NOTE: 'Note' };
      return { kind: 'Contact (vCard)', html: kv(rows.map(function (r) { return [label[r[0]], t(r[0] === 'ADR' || r[0] === 'N' ? r[1].replace(/;+/g, ' ').trim() : r[1])]; })) };
    }
    if (/^mecard:/i.test(s)) {
      var c = fields(s.slice(7));
      return { kind: 'Contact (MECARD)', html: kv([['Name', t((c.N || '').replace(/,/g, ' '))], ['Phone', t(c.TEL || '')], ['Email', t(c.EMAIL || '')], ['Website', t(c.URL || '')], ['Address', t(c.ADR || '')], ['Note', t(c.NOTE || '')]]) };
    }
    if (/^begin:vevent|^begin:vcalendar/i.test(s)) {
      var ev = {}; vcardLines(s).forEach(function (r) { if (!ev[r[0]]) { ev[r[0]] = r[1]; } });
      return { kind: 'Calendar event', html: kv([['Title', t(ev.SUMMARY || '')], ['Starts', t(ev.DTSTART || '')], ['Ends', t(ev.DTEND || '')], ['Place', t(ev.LOCATION || '')], ['Details', t(ev.DESCRIPTION || '')]]) };
    }
    if ((m = /^mailto:([^?]*)(\?.*)?$/i.exec(s))) {
      var q = new URLSearchParams((m[2] || '').slice(1));
      return { kind: 'Email', html: kv([['To', t(decodeURIComponent(m[1]))], ['Subject', t(q.get('subject') || '')], ['Message', t(q.get('body') || '')]]) };
    }
    if ((m = /^matmsg:(.*)$/i.exec(s))) { var mm = fields(m[1]); return { kind: 'Email', html: kv([['To', t(mm.TO || '')], ['Subject', t(mm.SUB || '')], ['Message', t(mm.BODY || '')]]) }; }
    if ((m = /^tel:(.+)$/i.exec(s))) { return { kind: 'Phone number', html: kv([['Number', t(m[1])]]) }; }
    if ((m = /^(?:sms|smsto|mmsto):([^:?]*)[:?]?(?:body=)?(.*)$/i.exec(s))) { return { kind: 'Text message', html: kv([['To', t(m[1])], ['Message', t(decodeURIComponent(m[2] || ''))]]) }; }
    if ((m = /^geo:(-?[\d.]+),(-?[\d.]+)/i.exec(s))) {
      var osm = 'https://www.openstreetmap.org/?mlat=' + m[1] + '&mlon=' + m[2] + '#map=16/' + m[1] + '/' + m[2];
      return { kind: 'Location', html: kv([['Latitude', t(m[1])], ['Longitude', t(m[2])], ['Map', linkOut(osm)]]) };
    }
    if (/^otpauth(-migration)?:\/\//i.test(s)) {
      var lbl = ''; try { lbl = decodeURIComponent(s.replace(/^otpauth:\/\/[^/]+\//i, '').split('?')[0]); } catch (e2) { /* ignore */ }
      return { kind: 'Two-factor (2FA) secret', html: kv([['Account', t(lbl)]]) + '<p class="qs-note qs-warn">This code holds a secret that generates sign-in codes. Anyone who sees it can copy your 2FA. Don’t share a photo of it.</p>' };
    }
    if (/^(bitcoin|ethereum|litecoin|bitcoincash|dogecoin|monero|solana|tron):/i.test(s)) {
      return { kind: 'Crypto payment request', html: '<p class="qs-note qs-warn">This is a cryptocurrency payment request. Payments can’t be reversed; check the address with the person you are paying through another channel.</p>' };
    }
    if (/^bcd\n/i.test(s) && /\nSCT\n/i.test(s)) {
      var L = s.split('\n');
      return { kind: 'Bank transfer (EPC / SEPA)', html: kv([['Payee', t(L[5] || '')], ['IBAN', t(L[6] || '')], ['Amount', t(L[7] || '')], ['Reference', t(L[9] || L[10] || '')]]) + '<p class="qs-note qs-warn">Check the payee and IBAN before you pay.</p>' };
    }
    if (/^upi:\/\/pay/i.test(low)) { return { kind: 'UPI payment request', html: '<p class="qs-note qs-warn">This is a UPI payment request. Check the payee name in your payment app before you pay.</p>' }; }
    if (/^[a-z][a-z0-9+.-]*:\/\//i.test(s)) { return { kind: 'App link', html: kv([['Scheme', t(s.split(':')[0])]]) + '<p class="qs-note">This opens an app, not a web page.</p>' }; }
    return { kind: 'Text', html: '' };
  }
  function hex(bytes) {
    var out = []; for (var i = 0; i < bytes.length && i < 512; i++) { out.push((bytes[i] < 16 ? '0' : '') + bytes[i].toString(16)); }
    return out.join(' ') + (bytes.length > 512 ? ' …' : '');
  }

  // ---------- results ----------
  function addResult(r, source) {
    var key = r.format + '|' + r.text + '|' + (r.bytes ? r.bytes.length : 0);
    if (seen[key]) { return false; }
    seen[key] = true; count++;
    var d = describe(r.text), binary = r.contentType === 'Binary' || r.contentType === 'Mixed';
    var meta = [NAMES[r.format] || r.format];
    if (r.version) { meta.push((r.format === 'RMQRCode' ? 'size ' : 'version ') + r.version); }
    if (r.ecLevel) { meta.push('error correction ' + r.ecLevel); }
    if (r.isInverted) { meta.push('light on dark'); }
    if (r.isMirrored) { meta.push('mirrored'); }
    if (r.sequenceSize > 1) { meta.push('part ' + (r.sequenceIndex + 1) + ' of ' + r.sequenceSize); }
    var card = document.createElement('section');
    card.className = 'qs-card';
    card.innerHTML = '<header class="qs-card-h"><h3 class="fs-h6 m-0">' + esc(d.kind) + '</h3><span class="qs-meta">' + esc(meta.join(' · ')) + '</span></header>' +
      d.html + '<pre class="qs-text" dir="auto">' + esc(r.text) + '</pre>' +
      (binary && r.bytes ? '<details class="qs-bytes"><summary>Raw bytes (' + r.bytes.length + ')</summary><pre>' + hex(r.bytes) + '</pre></details>' : '') +
      '<div class="gt-btns"><button type="button" class="btn btn-outline-primary btn-sm qs-copy">Copy text</button><span class="qs-src">' + esc(source) + '</span></div>';
    card.querySelector('.qs-copy').addEventListener('click', function () { T.copy(r.text, this); });
    $('qs-results').insertBefore(card, $('qs-results').firstChild);
    if (r.sequenceSize > 1) { joinParts(r); }
    return true;
  }
  function joinParts(r) { // structured append: several QR codes that carry one message
    var id = r.sequenceId || 'seq', p = parts[id] || (parts[id] = { size: r.sequenceSize, got: {} });
    p.got[r.sequenceIndex] = r.text;
    var have = Object.keys(p.got).length;
    if (have === p.size) {
      var all = ''; for (var i = 0; i < p.size; i++) { all += p.got[i]; }
      addResult({ format: r.format, text: all, version: '', ecLevel: '', sequenceSize: 0, contentType: 'Text' }, 'Joined from ' + p.size + ' linked codes');
    } else {
      T.status($('qs-status'), 'Found part ' + (r.sequenceIndex + 1) + ' of ' + p.size + ' linked codes. Scan the others to join them.');
    }
  }
  function outline(cv, results, scaleX, scaleY) {
    var x = cv.getContext('2d');
    x.lineWidth = Math.max(3, cv.width / 200); x.strokeStyle = '#00d26a';
    results.forEach(function (r) {
      var p = r.position; if (!p) { return; }
      x.beginPath();
      x.moveTo(p.topLeft.x * scaleX, p.topLeft.y * scaleY); x.lineTo(p.topRight.x * scaleX, p.topRight.y * scaleY);
      x.lineTo(p.bottomRight.x * scaleX, p.bottomRight.y * scaleY); x.lineTo(p.bottomLeft.x * scaleX, p.bottomLeft.y * scaleY);
      x.closePath(); x.stroke();
    });
  }

  // ---------- images ----------
  function scanImage(blob, label) {
    stopCamera();
    T.status($('qs-status'), 'Reading the image…');
    var bmpP = window.createImageBitmap ? createImageBitmap(blob) : Promise.reject(new Error('This browser can’t read images here.'));
    bmpP.then(function (bmp) {
      var cv = $('qs-image'), max = 4000, k = Math.min(1, max / Math.max(bmp.width, bmp.height));
      cv.width = Math.round(bmp.width * k); cv.height = Math.round(bmp.height * k);
      var x = cv.getContext('2d'); x.drawImage(bmp, 0, 0, cv.width, cv.height);
      $('qs-stage').hidden = false; $('qs-video').hidden = true; $('qs-aim').hidden = true; $('qs-camctl').hidden = true; cv.hidden = false;
      var ov = $('qs-overlay'); ov.width = cv.width; ov.height = cv.height; ov.getContext('2d').clearRect(0, 0, ov.width, ov.height);
      return Z.readBarcodes(x.getImageData(0, 0, cv.width, cv.height), opts(true)).then(function (rs) {
        rs = rs.filter(function (r) { return r.isValid; });
        outline(ov, rs, 1, 1);
        var added = 0; rs.forEach(function (r) { if (addResult(r, label)) { added++; } });
        if (!rs.length) {
          T.status($('qs-status'), 'No ' + ($('qs-all').checked ? 'code' : 'QR code') + ' found in this image. Try a sharper or closer photo' + ($('qs-all').checked ? '' : ', or tick “Also read barcodes” if it isn’t a QR code') + '.', 'error');
        } else {
          T.status($('qs-status'), rs.length + ' code' + (rs.length === 1 ? '' : 's') + ' found' + (added < rs.length ? ' (' + (rs.length - added) + ' already listed)' : '') + '.', 'ok');
        }
      });
    }).catch(function (e) { T.status($('qs-status'), 'Could not read that image: ' + e.message, 'error'); });
  }
  $('qs-file').addEventListener('change', function () { if (this.files[0]) { scanImage(this.files[0], this.files[0].name); } this.value = ''; });
  var stage = $('qs');
  ['dragenter', 'dragover'].forEach(function (ev) { stage.addEventListener(ev, function (e) { e.preventDefault(); stage.classList.add('is-over'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { stage.addEventListener(ev, function (e) { e.preventDefault(); stage.classList.remove('is-over'); }); });
  stage.addEventListener('drop', function (e) { var f = e.dataTransfer.files[0]; if (f && /^image\//.test(f.type)) { scanImage(f, f.name); } });
  document.addEventListener('paste', function (e) {
    var items = (e.clipboardData && e.clipboardData.items) || [];
    for (var i = 0; i < items.length; i++) {
      if (/^image\//.test(items[i].type)) { e.preventDefault(); scanImage(items[i].getAsFile(), 'Pasted image'); return; }
    }
  });

  // ---------- camera ----------
  function stopCamera() {
    scanning = false;
    if (stream) { stream.getTracks().forEach(function (tr) { tr.stop(); }); stream = null; }
    $('qs-video').srcObject = null;
    $('qs-camctl').hidden = true;
    $('qs-cam-btn').textContent = 'Scan with camera';
  }
  function startCamera(deviceId) {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      T.status($('qs-status'), 'This browser can’t use a camera here. Take a photo of the code and use “Scan an image”.', 'error'); return;
    }
    stopCamera();
    T.status($('qs-status'), 'Waiting for camera permission…');
    var c = deviceId ? { deviceId: { exact: deviceId } } : { facingMode: { ideal: 'environment' } };
    c.width = { ideal: 1280 }; c.height = { ideal: 720 };
    navigator.mediaDevices.getUserMedia({ video: c, audio: false }).then(function (s) {
      stream = s;
      var v = $('qs-video'); v.srcObject = s; v.hidden = false; $('qs-image').hidden = true; $('qs-aim').hidden = false;
      $('qs-stage').hidden = false; $('qs-camctl').hidden = false;
      $('qs-cam-btn').textContent = 'Restart camera';
      return v.play().then(function () {
        T.status($('qs-status'), 'Point the camera at a code. It’s read on this device; nothing is recorded or sent.');
        listCameras(s); setupTorch(s);
        scanning = true; loop();
      });
    }).catch(function (e) {
      var msg = e && e.name === 'NotAllowedError' ? 'Camera permission was refused. Allow the camera for this site in the browser’s settings, or use “Scan an image”.'
        : e && e.name === 'NotFoundError' ? 'No camera was found. Use “Scan an image” instead.' : 'The camera could not start: ' + (e && e.message);
      T.status($('qs-status'), msg, 'error');
    });
  }
  function listCameras(s) {
    navigator.mediaDevices.enumerateDevices().then(function (ds) {
      var cams = ds.filter(function (d) { return d.kind === 'videoinput'; }), cur = s.getVideoTracks()[0].getSettings().deviceId;
      $('qs-cams').innerHTML = cams.map(function (d, i) { return '<option value="' + esc(d.deviceId) + '"' + (d.deviceId === cur ? ' selected' : '') + '>' + esc(d.label || 'Camera ' + (i + 1)) + '</option>'; }).join('');
      $('qs-cams').parentNode.hidden = cams.length < 2;
    });
  }
  function setupTorch(s) {
    var tr = s.getVideoTracks()[0], caps = tr.getCapabilities ? tr.getCapabilities() : {};
    $('qs-torch').hidden = !caps.torch;
    $('qs-torch').setAttribute('aria-pressed', 'false');
  }
  $('qs-torch').addEventListener('click', function () {
    if (!stream) { return; }
    var on = this.getAttribute('aria-pressed') !== 'true', b = this;
    stream.getVideoTracks()[0].applyConstraints({ advanced: [{ torch: on }] }).then(function () { b.setAttribute('aria-pressed', on ? 'true' : 'false'); }).catch(function () { b.hidden = true; });
  });
  var work = document.createElement('canvas');
  function loop() {
    if (!scanning) { return; }
    var v = $('qs-video');
    if (!busy && v.readyState >= 2 && v.videoWidth) {
      busy = true;
      var k = Math.min(1, 1280 / Math.max(v.videoWidth, v.videoHeight));
      work.width = Math.round(v.videoWidth * k); work.height = Math.round(v.videoHeight * k);
      var x = work.getContext('2d', { willReadFrequently: true }); x.drawImage(v, 0, 0, work.width, work.height);
      Z.readBarcodes(x.getImageData(0, 0, work.width, work.height), opts(false)).then(function (rs) {
        rs = rs.filter(function (r) { return r.isValid; });
        var ov = $('qs-overlay'); ov.width = work.width; ov.height = work.height; ov.getContext('2d').clearRect(0, 0, ov.width, ov.height);
        if (rs.length) {
          outline(ov, rs, 1, 1);
          var added = 0; rs.forEach(function (r) { if (addResult(r, 'Camera')) { added++; } });
          if (added) {
            if (navigator.vibrate) { try { navigator.vibrate(60); } catch (e) { /* ignore */ } }
            T.status($('qs-status'), 'Found ' + count + ' code' + (count === 1 ? '' : 's') + '.' + ($('qs-keep').checked ? ' Still scanning.' : ''), 'ok');
            if (!$('qs-keep').checked) { stopCamera(); }
          }
        }
      }).catch(function () { /* a frame that fails is skipped */ }).then(function () { busy = false; });
    }
    requestAnimationFrame(loop);
  }
  $('qs-cam-btn').addEventListener('click', function () { startCamera(); });
  $('qs-stop').addEventListener('click', function () { stopCamera(); T.status($('qs-status'), 'Camera stopped.'); });
  $('qs-cams').addEventListener('change', function () { startCamera(this.value); });
  document.addEventListener('visibilitychange', function () { if (document.hidden && stream) { stopCamera(); T.status($('qs-status'), 'Camera stopped while the page was hidden.'); } });
}());
