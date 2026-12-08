from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

TOOLS.append(dict(
slug="json-formatter", cat="developer", icon="{ }", name="JSON Formatter & Validator",
short="Beautify, validate and minify JSON — plus convert JSON to CSV.",
keywords=["json beautifier", "json validator", "json to csv", "pretty print json", "minify json"],
title="JSON Formatter, Validator & Beautifier (+ JSON to CSV) | Toolboxar",
meta="Format, beautify, validate and minify JSON online with clear error messages and line numbers. Convert JSON arrays to CSV. Runs privately in your browser.",
h1="JSON Formatter & Validator",
sub="Paste JSON to pretty-print, validate, minify or convert it to CSV.",
related=["base64-encoder-decoder", "uuid-generator", "word-counter", "case-converter"],
ui='''<div class="field"><label for="in">JSON input</label><textarea id="in" class="code" spellcheck="false">{"name":"Toolboxar","tools":["json","qr","pdf"],"free":true,"stats":{"users":1200,"rating":4.9}}</textarea></div>''' +
   buttons(btn("fmt", "Format"), btn("min", "Minify", True), btn("csv", "To CSV", True), btn("cp", "Copy output", True), '<select id="ind" style="width:auto"><option value="2">2 spaces</option><option value="4">4 spaces</option><option value="tab">Tabs</option></select>') +
   '<div class="result" id="out"></div><div class="field" style="margin-top:12px"><label for="res">Output</label><textarea id="res" class="code" spellcheck="false" readonly></textarea></div>',
js="""
function parse(){var s=TBX.$('in').value;try{var j=JSON.parse(s);TBX.$('out').innerHTML='<span style="color:var(--ok);font-weight:700">✓ Valid JSON</span> · '+TBX.size(new Blob([s]).size);return j}catch(e){
 var m=/position (\\d+)/.exec(e.message),info='';if(m){var p=+m[1],pre=s.slice(0,p),line=pre.split('\\n').length,col=p-pre.lastIndexOf('\\n');info=' (line '+line+', column '+col+')'}
 TBX.$('out').innerHTML='<span class="err">✗ Invalid JSON: '+TBX.esc(e.message)+info+'</span>';return undefined}}
function ind(){var v=TBX.$('ind').value;return v==='tab'?'\\t':+v}
TBX.$('fmt').onclick=function(){var j=parse();if(j!==undefined)TBX.$('res').value=JSON.stringify(j,null,ind())};
TBX.$('min').onclick=function(){var j=parse();if(j!==undefined)TBX.$('res').value=JSON.stringify(j)};
TBX.$('cp').onclick=function(){TBX.copy(TBX.$('res').value)};
function flat(o,p,r){r=r||{};for(var k in o){var v=o[k],key=p?p+'.'+k:k;if(v&&typeof v==='object'&&!Array.isArray(v))flat(v,key,r);else r[key]=Array.isArray(v)?JSON.stringify(v):v}return r}
TBX.$('csv').onclick=function(){var j=parse();if(j===undefined)return;var arr=Array.isArray(j)?j:[j],rows=arr.map(function(x){return typeof x==='object'&&x?flat(x,''):{value:x}}),cols=[];
 rows.forEach(function(r){Object.keys(r).forEach(function(k){if(cols.indexOf(k)<0)cols.push(k)})});
 TBX.$('res').value=TBX.csv([cols].concat(rows.map(function(r){return cols.map(function(c){return r[c]===undefined?'':r[c]})})))};
TBX.$('fmt').click();
""",
content="""
<h2>How to use the JSON formatter</h2>
<p>Paste or type JSON into the input box and click <b>Format</b> to pretty-print it with consistent indentation, <b>Minify</b> to strip all whitespace for production, or <b>To CSV</b> to turn an array of objects into a spreadsheet-ready CSV. The validator runs every time and points to the line and column of any syntax error.</p>
<h2>Common JSON errors</h2>
<ul><li><b>Trailing commas</b> — <code>{"a":1,}</code> is invalid in JSON (though allowed in JavaScript).</li><li><b>Single quotes</b> — JSON strings and keys must use double quotes.</li><li><b>Unquoted keys</b> — <code>{name:"x"}</code> must be <code>{"name":"x"}</code>.</li><li><b>Comments</b> — standard JSON doesn't allow <code>//</code> or <code>/* */</code> comments.</li><li><b>Special values</b> — <code>undefined</code>, <code>NaN</code> and functions aren't valid JSON.</li></ul>
<h2>JSON to CSV</h2>
<p>When your JSON is an array of objects (a common API response format), each object becomes a row and each key becomes a column. Nested objects are flattened using dot notation (for example <code>stats.users</code>), and arrays are kept as JSON text in a single cell. Open the result in Excel or Google Sheets.</p>
<h2>Is my data safe?</h2>
<p>Yes. Formatting and validation happen entirely in your browser with the built-in JSON parser. Your data — which may include API keys, tokens or customer records — is never sent to a server.</p>
""",
faq=[
("What does JSON stand for?", "JavaScript Object Notation — a lightweight text format for exchanging data, defined by RFC 8259 and ECMA-404."),
("Why minify JSON?", "Removing whitespace makes payloads smaller and faster to transmit over the network."),
("Does it support very large files?", "Files of several megabytes work well in modern browsers."),
]))

TOOLS.append(dict(
slug="base64-encoder-decoder", cat="developer", icon="🔐", name="Base64 Encode / Decode",
short="Encode text or files to Base64 and decode Base64 back to text.",
keywords=["base64 encode", "base64 decode", "image to base64", "data uri"],
title="Base64 Encoder & Decoder — Text and Files (UTF-8) | Toolboxar",
meta="Encode text to Base64 or decode Base64 to text with full UTF-8 support. Convert files and images to Base64 data URIs. Free, private, and instant.",
h1="Base64 Encoder & Decoder",
sub="Convert text and files to Base64 and back — with full Unicode (UTF-8) support.",
related=["json-formatter", "uuid-generator", "password-generator", "case-converter"],
ui='''<div class="field"><label for="in">Input</label><textarea id="in" class="code">Hello, Toolboxar! 👋</textarea></div>''' +
   buttons(btn("enc", "Encode ↓"), btn("dec", "Decode ↓", True), '<label class="row" style="font-size:.9rem"><input type="checkbox" id="url"> URL-safe</label>', btn("cp", "Copy output", True)) +
   '<div class="field" style="margin-top:12px"><label for="res">Output</label><textarea id="res" class="code" readonly></textarea></div><div class="result" id="out"></div>' +
   '<h3>File or image to Base64</h3><div class="drop" id="drop"><b>Drop a file</b><span>to get its Base64 data URI</span></div><input type="file" id="file" hidden>',
js="""
function enc(s){var b=btoa(String.fromCharCode.apply(null,new TextEncoder().encode(s)));return TBX.$('url').checked?b.replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,''):b}
function dec(s){s=s.trim().replace(/^data:[^,]+,/,'').replace(/-/g,'+').replace(/_/g,'/').replace(/\\s/g,'');while(s.length%4)s+='=';var bin=atob(s),u=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);return new TextDecoder().decode(u)}
TBX.$('enc').onclick=function(){TBX.$('res').value=enc(TBX.$('in').value);TBX.$('out').innerHTML=''};
TBX.$('dec').onclick=function(){try{TBX.$('res').value=dec(TBX.$('in').value);TBX.$('out').innerHTML=''}catch(e){TBX.$('out').innerHTML='<span class="err">That isn\\'t valid Base64.</span>'}};
TBX.$('cp').onclick=function(){TBX.copy(TBX.$('res').value)};
TBX.dropzone(TBX.$('drop'),TBX.$('file'),function(fs){var r=new FileReader();r.onload=function(){TBX.$('res').value=r.result;TBX.$('out').innerHTML=TBX.esc(fs[0].name)+' → '+TBX.size(r.result.length)+' of Base64 text'};r.readAsDataURL(fs[0])});
TBX.$('enc').click();
""",
content="""
<h2>What is Base64?</h2>
<p>Base64 is a way of representing binary data using only 64 safe text characters (A–Z, a–z, 0–9, + and /). It's used to embed images in HTML and CSS as data URIs, send attachments in email (MIME), store binary values in JSON and XML, and pass data in HTTP headers such as Basic authentication.</p>
<h2>How to use this tool</h2>
<ul><li><b>Encode:</b> type or paste text and click Encode. Unicode characters such as emoji and accented letters are converted to UTF-8 first, so they round-trip correctly.</li><li><b>Decode:</b> paste a Base64 string and click Decode. Data-URI prefixes and missing padding are handled automatically.</li><li><b>URL-safe:</b> replaces + and / with - and _ and removes padding, as used in JWTs and URLs.</li><li><b>Files:</b> drop any file to get a ready-to-use data URI.</li></ul>
<h2>Example</h2>
<p>The text <code>Hello</code> encodes to <code>SGVsbG8=</code>. Base64 output is about 33% larger than the original because every 3 bytes become 4 characters.</p>
<h2>Base64 is not encryption</h2>
<p>Anyone can decode Base64 instantly. Never use it to protect passwords or secrets — use proper encryption or hashing instead.</p>
""",
faq=[
("Why does my decoded text look garbled?", "The original data may be binary (like an image) rather than text, or it may use a different character encoding."),
("What is the = at the end?", "Padding — it makes the output length a multiple of 4."),
("Is my data sent anywhere?", "No, encoding and decoding happen in your browser."),
]))

TOOLS.append(dict(
slug="qr-code-generator", cat="generators", icon="🔳", name="QR Code Generator",
short="Free QR codes for links, Wi-Fi, text, email and phone — no expiry.",
keywords=["qr code", "wifi qr code", "qr generator", "free qr code no expiry"],
title="Free QR Code Generator — Wi-Fi, URL, Text (No Expiry, No Sign-Up) | Toolboxar",
meta="Create free QR codes for websites, Wi-Fi networks, text, email, phone and SMS. Download as PNG or SVG. Static codes that never expire — no sign-up.",
h1="Free QR Code Generator",
sub="Static QR codes that never expire — for links, Wi-Fi, text and more. Download PNG or SVG.",
related=["password-generator", "uuid-generator", "image-resizer", "word-counter"],
libs=["https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.min.js"],
ui=fields(select("type", "QR type", [("url", "Website / URL"), ("text", "Plain text"), ("wifi", "Wi-Fi network"), ("email", "Email"), ("tel", "Phone call"), ("sms", "SMS")], "url")) +
   '<div id="f-url" class="fields">' + field("url", "URL", "https://toolboxar.com", type="url") + '</div>' +
   '<div id="f-text" class="hidden"><div class="field"><label for="text">Text</label><textarea id="text" style="min-height:90px">Hello from Toolboxar!</textarea></div></div>' +
   '<div id="f-wifi" class="fields hidden">' + field("ssid", "Network name (SSID)", "MyWiFi", type="text") + field("wpass", "Password", "", type="text") + select("enc", "Security", [("WPA", "WPA/WPA2/WPA3"), ("WEP", "WEP"), ("nopass", "None")], "WPA") + '</div>' +
   '<div id="f-email" class="fields hidden">' + field("em", "Email address", "hello@example.com", type="email") + field("subj", "Subject", "", type="text") + '</div>' +
   '<div id="f-tel" class="fields hidden">' + field("tel", "Phone number", "+15551234567", type="text") + '</div>' +
   '<div id="f-sms" class="fields hidden">' + field("smsn", "Phone number", "+15551234567", type="text") + field("smsb", "Message", "", type="text") + '</div>' +
   fields(field("size", "Size (px)", "512"), field("fg", "Color", "#111827", type="text"), select("ecc", "Error correction", [("L", "Low (7%)"), ("M", "Medium (15%)"), ("Q", "Quartile (25%)"), ("H", "High (30%)")], "M")) +
   '<div style="text-align:center;margin-top:18px"><canvas id="qr" width="512" height="512" style="width:240px;height:240px;border-radius:12px;background:#fff;padding:0"></canvas></div>' +
   buttons(btn("png", "Download PNG"), btn("svg", "Download SVG", True)),
js="""
function esc(s){return s.replace(/([\\\\;,:"])/g,'\\\\$1')}
function payload(){var t=TBX.$('type').value;
 if(t==='url')return TBX.$('url').value;if(t==='text')return TBX.$('text').value;
 if(t==='wifi')return 'WIFI:T:'+TBX.$('enc').value+';S:'+esc(TBX.$('ssid').value)+';'+(TBX.$('enc').value==='nopass'?'':'P:'+esc(TBX.$('wpass').value)+';')+';';
 if(t==='email')return 'mailto:'+TBX.$('em').value+(TBX.$('subj').value?'?subject='+encodeURIComponent(TBX.$('subj').value):'');
 if(t==='tel')return 'tel:'+TBX.$('tel').value;return 'SMSTO:'+TBX.$('smsn').value+':'+TBX.$('smsb').value}
var q;function make(){['url','text','wifi','email','tel','sms'].forEach(function(k){TBX.$('f-'+k).classList.toggle('hidden',TBX.$('type').value!==k)});
 try{q=qrcode(0,TBX.$('ecc').value);q.addData(unescape(encodeURIComponent(payload())));q.make()}catch(e){return}
 var n=q.getModuleCount(),size=Math.max(128,Math.min(2048,TBX.num('size')||512)),c=TBX.$('qr'),m=4,cell=size/(n+2*m);c.width=c.height=size;var x=c.getContext('2d');
 x.fillStyle='#fff';x.fillRect(0,0,size,size);x.fillStyle=TBX.$('fg').value||'#000';
 for(var r=0;r<n;r++)for(var k=0;k<n;k++)if(q.isDark(r,k))x.fillRect(Math.floor((k+m)*cell),Math.floor((r+m)*cell),Math.ceil(cell),Math.ceil(cell))}
TBX.$('tool').addEventListener('input',make);TBX.$('tool').addEventListener('change',make);
TBX.$('png').onclick=function(){TBX.$('qr').toBlob(function(b){TBX.download(b,'qr-code.png')})};
TBX.$('svg').onclick=function(){var n=q.getModuleCount(),m=4,p='';for(var r=0;r<n;r++)for(var k=0;k<n;k++)if(q.isDark(r,k))p+='M'+(k+m)+' '+(r+m)+'h1v1h-1z';
 var s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+(n+2*m)+' '+(n+2*m)+'" shape-rendering="crispEdges"><rect width="100%" height="100%" fill="#fff"/><path d="'+p+'" fill="'+(TBX.$('fg').value||'#000')+'"/></svg>';TBX.download(new Blob([s],{type:'image/svg+xml'}),'qr-code.svg')};
make();
""",
content="""
<h2>How to make a QR code</h2>
<ol><li>Choose what the QR code should do: open a website, join a Wi-Fi network, show text, start an email, call a phone number or send an SMS.</li><li>Fill in the details — the preview updates instantly.</li><li>Adjust the size, color and error correction if you like.</li><li>Download as <b>PNG</b> for screens and documents, or <b>SVG</b> for print, where it scales to any size without blurring.</li></ol>
<h2>Free forever — no expiry, no tracking</h2>
<p>Many “free” QR generators create <i>dynamic</i> codes that redirect through their servers and stop working when a trial ends. Toolboxar creates <b>static</b> QR codes: the information is encoded directly in the pattern, so the code works forever, has no scan limits and doesn't route your visitors through anyone else's server.</p>
<h2>Wi-Fi QR codes</h2>
<p>A Wi-Fi QR code lets guests join your network by pointing their phone camera at it — no typing long passwords. Modern iPhones and Android phones support this natively. Print it for your home, office, café or Airbnb. The password is encoded in the image itself and never sent to us.</p>
<h2>Tips for reliable scanning</h2>
<ul><li>Keep strong contrast: dark code on a light background.</li><li>Leave the white border (quiet zone) around the code.</li><li>For print, make the code at least 2 × 2 cm (0.8 × 0.8 in); larger if it'll be scanned from a distance.</li><li>Use higher error correction (Q or H) if the code may get scratched or if you'll place a small logo over it.</li><li>Shorter URLs produce simpler, easier-to-scan codes.</li></ul>
""",
faq=[
("Do these QR codes expire?", "No. They're static codes with the data encoded directly, so they work for as long as the destination exists."),
("Can I track scans?", "Static codes can't count scans. Add UTM parameters to your URL to see QR traffic in your analytics."),
("Can I use them commercially?", "Yes — on menus, packaging, flyers or anywhere else, free of charge."),
("Is my Wi-Fi password safe?", "The code is generated in your browser; nothing is sent to our servers."),
]))

TOOLS.append(dict(
slug="password-generator", cat="generators", icon="🔑", name="Password Generator",
short="Strong random passwords and passphrases, with a strength meter.",
keywords=["random password", "strong password", "passphrase", "password strength"],
title="Strong Password Generator — Random & Secure | Toolboxar",
meta="Generate strong, random passwords and passphrases using your browser's cryptographic random generator. Choose length and character types. Nothing is stored or sent.",
h1="Strong Password Generator",
sub="Create secure, random passwords instantly — generated on your device, never sent anywhere.",
related=["uuid-generator", "qr-code-generator", "base64-encoder-decoder", "word-counter"],
ui='<div class="out-mono" id="pw"></div><div class="strength"><i id="sb"></i></div><div class="note" id="sl"></div>' +
   fields(field("len", "Length", "20"), select("mode", "Type", [("chars", "Random characters"), ("words", "Passphrase (words)")], "chars")) +
   '<div class="row" style="margin-top:12px" id="opts"><label><input type="checkbox" id="lo" checked> a–z</label><label><input type="checkbox" id="up" checked> A–Z</label><label><input type="checkbox" id="nu" checked> 0–9</label><label><input type="checkbox" id="sy" checked> !@#$</label><label><input type="checkbox" id="amb"> Avoid look-alikes (l, 1, O, 0)</label></div>' +
   buttons(btn("gen", "Generate new"), btn("cp", "Copy", True)),
js="""
var W='apple brave cloud dance eagle flame grape house ivory jolly karma lemon mango noble ocean piano quiet river solar tiger ultra vivid whale xenon yacht zebra amber blaze cedar delta ember frost globe haven indigo jumbo koala lunar maple nectar orbit pearl quartz robin spark tulip umbra velvet willow yonder zesty acorn bison candy dingo elbow fable gecko hazel igloo jewel kayak llama mocha nylon otter panda quill raven salsa toast unity viola waltz yodel zippy'.split(' ');
function rnd(n){var a=new Uint32Array(1),lim=Math.floor(4294967296/n)*n;do{crypto.getRandomValues(a)}while(a[0]>=lim);return a[0]%n}
function gen(){var len=Math.max(4,Math.min(128,TBX.num('len'))),pw,bits;
 if(TBX.$('mode').value==='words'){var n=Math.max(3,Math.min(12,Math.round(len/4))),w=[];for(var i=0;i<n;i++)w.push(W[rnd(W.length)]);w.push(rnd(100));pw=w.join('-');bits=n*Math.log2(W.length)+Math.log2(100)}
 else{var s='';if(TBX.$('lo').checked)s+='abcdefghijklmnopqrstuvwxyz';if(TBX.$('up').checked)s+='ABCDEFGHIJKLMNOPQRSTUVWXYZ';if(TBX.$('nu').checked)s+='0123456789';if(TBX.$('sy').checked)s+='!@#$%^&*()-_=+[]{};:,.?';
  if(TBX.$('amb').checked)s=s.replace(/[lI1O0o]/g,'');if(!s)s='abcdefghijklmnopqrstuvwxyz';pw='';for(var j=0;j<len;j++)pw+=s[rnd(s.length)];bits=len*Math.log2(s.length)}
 TBX.$('pw').textContent=pw;var pct=Math.min(100,bits/128*100),col=bits<50?'#dc2626':bits<80?'#f59e0b':'#16a34a';TBX.$('sb').style.width=pct+'%';TBX.$('sb').style.background=col;
 TBX.$('sl').textContent=Math.round(bits)+' bits of entropy — '+(bits<50?'weak':bits<80?'good':bits<110?'strong':'excellent');}
TBX.$('gen').onclick=gen;TBX.$('cp').onclick=function(){TBX.copy(TBX.$('pw').textContent)};TBX.$('tool').addEventListener('change',gen);TBX.$('len').addEventListener('input',gen);gen();
""",
content="""
<h2>What makes a password strong?</h2>
<p>Password strength comes from <b>length</b> and <b>randomness</b>. A truly random password of 16+ characters using upper- and lowercase letters, numbers and symbols would take attackers longer than the age of the universe to guess by brute force. Human-chosen passwords — names, dates, keyboard patterns, “P@ssw0rd!” — are easy to crack because attackers try those patterns first.</p>
<h2>How this generator works</h2>
<p>Passwords are generated with <code>crypto.getRandomValues()</code>, your browser's cryptographically secure random number generator, using rejection sampling so every character is equally likely. Nothing is stored, logged or transmitted. The strength meter shows the password's <b>entropy</b> in bits: each extra bit doubles the number of guesses needed.</p>
<h2>Passphrases</h2>
<p>A passphrase like <code>maple-orbit-tiger-velvet-42</code> is easier to remember and type, especially on phones, while still being strong when the words are chosen randomly. Use more words for more security.</p>
<h2>Password best practices</h2>
<ul><li>Use a different password for every account, so one breach doesn't expose others.</li><li>Store passwords in a reputable password manager.</li><li>Turn on two-factor authentication (2FA) wherever it's offered — ideally with an authenticator app or passkey.</li><li>Change a password immediately if a service you use reports a breach.</li></ul>
""",
faq=[
("How long should my password be?", "At least 12–16 random characters for most accounts; 20+ for email, banking and password-manager master passwords (or a 5–6 word passphrase)."),
("Is it safe to generate passwords online?", "This page generates them locally in your browser and never sends them anywhere. You can even disconnect from the internet after the page loads."),
("Why avoid look-alike characters?", "Characters like l, 1, O and 0 are easy to confuse when you must read or type a password manually."),
]))

TOOLS.append(dict(
slug="uuid-generator", cat="generators", icon="🆔", name="UUID / GUID Generator",
short="Generate random v4 or time-ordered v7 UUIDs in bulk.",
keywords=["guid", "uuid v4", "uuid v7", "unique id"],
title="UUID Generator — Bulk v4 & v7 UUID / GUID | Toolboxar",
meta="Generate random UUID v4 or time-ordered UUID v7 identifiers in bulk. Uppercase, no-hyphen and quoted options. Cryptographically secure and free.",
h1="UUID / GUID Generator",
sub="Generate universally unique identifiers — one or thousands at a time.",
related=["password-generator", "json-formatter", "base64-encoder-decoder", "qr-code-generator"],
ui=fields(field("n", "How many", "10"), select("v", "Version", [("4", "Version 4 (random)"), ("7", "Version 7 (time-ordered)")], "4"),
          select("fmt", "Format", [("std", "Standard (lowercase)"), ("up", "UPPERCASE"), ("nh", "No hyphens"), ("br", "{Braces}")], "std")) +
   buttons(btn("gen", "Generate"), btn("cp", "Copy all", True)) + '<div class="field" style="margin-top:12px"><textarea id="res" class="code" readonly style="min-height:240px"></textarea></div>',
js="""
function hex(b){return Array.from(b,function(x){return x.toString(16).padStart(2,'0')}).join('')}
function v4(){if(crypto.randomUUID)return crypto.randomUUID();var b=crypto.getRandomValues(new Uint8Array(16));b[6]=b[6]&15|64;b[8]=b[8]&63|128;var h=hex(b);return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20)}
function v7(){var b=crypto.getRandomValues(new Uint8Array(16)),t=Date.now();for(var i=5;i>=0;i--){b[i]=t%256;t=Math.floor(t/256)}b[6]=b[6]&15|112;b[8]=b[8]&63|128;var h=hex(b);return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20)}
function gen(){var n=Math.max(1,Math.min(10000,Math.round(TBX.num('n')))),f=TBX.$('fmt').value,out=[];for(var i=0;i<n;i++){var u=TBX.$('v').value==='7'?v7():v4();if(f==='up')u=u.toUpperCase();if(f==='nh')u=u.replace(/-/g,'');if(f==='br')u='{'+u+'}';out.push(u)}TBX.$('res').value=out.join('\\n')}
TBX.$('gen').onclick=gen;TBX.$('cp').onclick=function(){TBX.copy(TBX.$('res').value)};gen();
""",
content="""
<h2>What is a UUID?</h2>
<p>A UUID (Universally Unique Identifier), also called a GUID in Microsoft environments, is a 128-bit value written as 32 hexadecimal digits in five groups, like <code>3f2b8c1e-9d4a-4e6b-8f21-6c0d9a7b5e43</code>. UUIDs let different systems create IDs independently without coordinating, with a practically zero chance of collision.</p>
<h2>Version 4 vs version 7</h2>
<ul><li><b>UUID v4</b> is made of 122 random bits. It's the most widely used version for database keys, API request IDs and file names.</li><li><b>UUID v7</b> (standardized in RFC 9562) starts with a millisecond Unix timestamp followed by random bits. Because new IDs sort in creation order, v7 performs much better as a database primary key, keeping B-tree indexes compact.</li></ul>
<h2>How likely is a collision?</h2>
<p>With 122 random bits, you'd need to generate about 2.7 quintillion v4 UUIDs to reach a 50% chance of a single duplicate. In practice, collisions don't happen.</p>
<h2>How this generator works</h2>
<p>IDs are created in your browser with the Web Crypto API (<code>crypto.randomUUID</code> and <code>crypto.getRandomValues</code>), which is cryptographically secure. Generate up to 10,000 at a time and copy them in your preferred format.</p>
""",
faq=[
("Are UUID and GUID the same?", "Yes. GUID is Microsoft's name for the same 128-bit identifier format."),
("Should I use v4 or v7 for database keys?", "v7 is usually better for primary keys because it's time-ordered, which improves index performance."),
("Are these UUIDs secure tokens?", "v4 UUIDs are random but not designed as secrets. Use a dedicated token generator for session or API keys."),
]))
