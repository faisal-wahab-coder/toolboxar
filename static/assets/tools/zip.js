/* Minimal ZIP writer (stored entries, no compression) shared by the tools that download several files.
   FWTools.zip([{name, data: Uint8Array | string}]) -> Blob. Plain ES5. */
(function () {
  'use strict';
  var CRC = (function () {
    var t = new Uint32Array(256);
    for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) { c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; } t[n] = c >>> 0; }
    return t;
  }());
  function crc32(u8) { var c = 0xFFFFFFFF; for (var i = 0; i < u8.length; i++) { c = CRC[(c ^ u8[i]) & 0xFF] ^ (c >>> 8); } return (c ^ 0xFFFFFFFF) >>> 0; }
  window.FWTools.crc32 = crc32;
  /* toPng(canvas, rgb): PNG bytes; rgb = true writes 24-bit RGB with no alpha channel (stores ask for this). */
  function toPng(canvas, rgb) {
    if (!rgb) {
      return new Promise(function (res) {
        canvas.toBlob(function (b) { blobBytes(b).then(res); }, 'image/png');
      });
    }
    var W = canvas.width, H = canvas.height, px = canvas.getContext('2d').getImageData(0, 0, W, H).data;
    var stride = W * 3, raw = new Uint8Array((stride + 1) * H), prev = new Uint8Array(stride), cur = new Uint8Array(stride);
    for (var y = 0; y < H; y++) {
      for (var x = 0, i = y * W * 4, j = 0; x < W; x++, i += 4) { cur[j++] = px[i]; cur[j++] = px[i + 1]; cur[j++] = px[i + 2]; }
      var o = y * (stride + 1);
      raw[o] = 4; // Paeth filter
      for (var k = 0; k < stride; k++) {
        var a = k >= 3 ? cur[k - 3] : 0, b2 = prev[k], c = k >= 3 ? prev[k - 3] : 0;
        var pa = Math.abs(b2 - c), pb = Math.abs(a - c), pc = Math.abs(a + b2 - 2 * c);
        raw[o + 1 + k] = (cur[k] - (pa <= pb && pa <= pc ? a : pb <= pc ? b2 : c)) & 255;
      }
      var tmp = prev; prev = cur; cur = tmp;
    }
    return zlib(raw).then(function (z) {
      var ihdr = new DataView(new ArrayBuffer(13));
      ihdr.setUint32(0, W); ihdr.setUint32(4, H); ihdr.setUint8(8, 8); ihdr.setUint8(9, 2); // 8-bit RGB
      var parts = [new Uint8Array([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', new Uint8Array(ihdr.buffer)), chunk('IDAT', z), chunk('IEND', new Uint8Array(0))];
      var len = parts.reduce(function (s, q) { return s + q.length; }, 0), out = new Uint8Array(len), at = 0;
      parts.forEach(function (q) { out.set(q, at); at += q.length; });
      return out;
    });
  }
  function chunk(type, data) {
    var out = new Uint8Array(12 + data.length), dv = new DataView(out.buffer);
    dv.setUint32(0, data.length);
    for (var i = 0; i < 4; i++) { out[4 + i] = type.charCodeAt(i); }
    out.set(data, 8);
    dv.setUint32(8 + data.length, window.FWTools.crc32(out.subarray(4, 8 + data.length)));
    return out;
  }
  function blobBytes(b) {
    return new Promise(function (res, rej) {
      var r = new FileReader();
      r.onload = function () { res(new Uint8Array(r.result)); };
      r.onerror = rej;
      r.readAsArrayBuffer(b);
    });
  }
  function zlib(u8) {
    if (window.CompressionStream) { // 'deflate' is the zlib format PNG uses
      var s = new Blob([u8]).stream().pipeThrough(new CompressionStream('deflate'));
      return new Response(s).blob().then(blobBytes);
    }
    // Older browsers: stored (uncompressed) deflate blocks. Valid, just larger.
    var n = Math.ceil(u8.length / 65535) || 1, out = new Uint8Array(2 + u8.length + n * 5 + 4), at = 2, s1 = 1, s2 = 0;
    out[0] = 0x78; out[1] = 0x01;
    for (var i = 0; i < n; i++) {
      var part = u8.subarray(i * 65535, (i + 1) * 65535), L = part.length;
      out[at++] = i === n - 1 ? 1 : 0; out[at++] = L & 255; out[at++] = L >> 8; out[at++] = ~L & 255; out[at++] = (~L >> 8) & 255;
      out.set(part, at); at += L;
    }
    for (var k = 0; k < u8.length; k++) { s1 = (s1 + u8[k]) % 65521; s2 = (s2 + s1) % 65521; }
    new DataView(out.buffer).setUint32(at, ((s2 << 16) | s1) >>> 0);
    return Promise.resolve(out);
  }
  window.FWTools.toPng = toPng;

  window.FWTools.zip = function (files) {
    var enc = new TextEncoder(), parts = [], central = [], offset = 0, now = new Date();
    var dosTime = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1), dosDate = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    files.forEach(function (f) {
      var data = typeof f.data === 'string' ? enc.encode(f.data) : f.data, name = enc.encode(f.name), crc = crc32(data), size = data.length;
      var h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(10, dosTime, true); h.setUint16(12, dosDate, true);
      h.setUint32(14, crc, true); h.setUint32(18, size, true); h.setUint32(22, size, true); h.setUint16(26, name.length, true);
      parts.push(new Uint8Array(h.buffer), name, data);
      var c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(12, dosTime, true); c.setUint16(14, dosDate, true);
      c.setUint32(16, crc, true); c.setUint32(20, size, true); c.setUint32(24, size, true); c.setUint16(28, name.length, true); c.setUint32(42, offset, true);
      central.push(new Uint8Array(c.buffer), name);
      offset += 30 + name.length + size;
    });
    var cd = central.reduce(function (s, p) { return s + p.length; }, 0), e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, cd, true); e.setUint32(16, offset, true);
    return new Blob(parts.concat(central, [new Uint8Array(e.buffer)]), { type: 'application/zip' });
  };
}());
