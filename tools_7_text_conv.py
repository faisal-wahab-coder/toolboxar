from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

TOOLS.append(dict(
slug="word-counter", cat="text", icon="🔢", name="Word & Character Counter",
short="Count words, characters, sentences and reading time as you type.",
keywords=["character counter", "word count", "reading time", "letter count", "sentence counter"],
title="Word Counter & Character Counter — With Reading Time | Toolboxar",
meta="Count words, characters (with and without spaces), sentences, paragraphs, reading and speaking time, plus character limits for X, Instagram, meta titles and descriptions.",
h1="Word & Character Counter",
sub="Paste or type your text — counts update live.",
related=["case-converter", "json-formatter", "percentage-calculator", "password-generator"],
ui='<div class="stats" id="st"></div><div class="field" style="margin-top:14px"><textarea id="t" style="min-height:260px" placeholder="Start typing or paste your text here…"></textarea></div><div id="lim" class="stats"></div><div class="scroll" style="max-height:220px"><table class="tbl"><thead><tr><th>Top keywords</th><th>Count</th><th>Density</th></tr></thead><tbody id="kw"></tbody></table></div>',
js="""
var STOP=' the a an and or but of to in on at for with is are was were be been it this that as by from i you he she we they my your our their not no so if then than there here have has had do does did can will just about into over also more most very'.split(' ');
var LIM=[['X (Twitter) post',280],['Meta title',60],['Meta description',160],['Instagram caption',2200],['SMS',160]];
function calc(){var s=TBX.$('t').value,words=(s.match(/[\\p{L}\\p{N}'’-]+/gu)||[]),wc=words.length,ch=s.length,ns=s.replace(/\\s/g,'').length,sent=(s.match(/[^.!?…]+[.!?…]+/g)||[]).length||(s.trim()?1:0),par=s.split(/\\n\\s*\\n/).filter(function(p){return p.trim()}).length;
 var rt=wc/238,sp=wc/150,fmt=function(m){return m<1?Math.round(m*60)+' sec':Math.floor(m)+' min '+Math.round(m%1*60)+' sec'};
 TBX.$('st').innerHTML=[[wc,'Words'],[ch,'Characters'],[ns,'Characters (no spaces)'],[sent,'Sentences'],[par,'Paragraphs'],[fmt(rt),'Reading time'],[fmt(sp),'Speaking time'],[(wc/275).toFixed(1),'Pages (single-spaced)']].map(function(x){return '<div class="stat"><b>'+(typeof x[0]==='number'?x[0].toLocaleString():x[0])+'</b><span>'+x[1]+'</span></div>'}).join('');
 TBX.$('lim').innerHTML=LIM.map(function(l){var ok=ch<=l[1];return '<div class="stat"><b style="color:'+(ok?'var(--ok)':'var(--err)')+'">'+ch+' / '+l[1]+'</b><span>'+l[0]+'</span></div>'}).join('');
 var f={};words.forEach(function(w){w=w.toLowerCase();if(w.length>2&&STOP.indexOf(w)<0)f[w]=(f[w]||0)+1});
 TBX.$('kw').innerHTML=Object.keys(f).sort(function(a,b){return f[b]-f[a]}).slice(0,10).map(function(k){return '<tr><td>'+TBX.esc(k)+'</td><td>'+f[k]+'</td><td>'+(f[k]/wc*100).toFixed(1)+'%</td></tr>'}).join('')||'<tr><td colspan=3>—</td></tr>'}
TBX.$('t').addEventListener('input',calc);calc();
""",
content="""
<h2>How the word counter works</h2>
<p>Type or paste any text and Toolboxar instantly counts words, characters with and without spaces, sentences and paragraphs. It also estimates reading time (at about 238 words per minute, the average adult silent reading speed found in research) and speaking time (about 150 words per minute for presentations and speeches).</p>
<h2>Character limits at a glance</h2>
<p>The limits panel turns red when your text is too long for common destinations:</p>
<ul><li><b>X (Twitter):</b> 280 characters for standard accounts.</li><li><b>Meta title:</b> about 50–60 characters before Google truncates it.</li><li><b>Meta description:</b> about 150–160 characters.</li><li><b>Instagram caption:</b> 2,200 characters.</li><li><b>SMS:</b> 160 characters per standard message.</li></ul>
<h2>Keyword density</h2>
<p>The keyword table lists the most frequent meaningful words (common words like “the” and “and” are ignored) and how often they appear as a percentage of total words. It helps writers avoid overusing a word and helps SEO writers check that the main topic is clearly represented — without stuffing keywords.</p>
<h2>Typical word counts</h2>
<ul><li>Tweet/post: 30–50 words</li><li>Blog post: 1,000–2,000 words</li><li>College admission essay: 250–650 words</li><li>Short story: 1,000–7,500 words</li><li>Novel: 70,000–100,000 words</li></ul>
<h2>Privacy</h2>
<p>Your text is analyzed in your browser and never uploaded or saved.</p>
""",
faq=[
("How are words counted?", "Any run of letters or numbers (including hyphenated words and contractions) counts as one word, matching how most word processors count."),
("How many pages is 1,000 words?", "About 2 pages single-spaced or 4 pages double-spaced with 12-point font and standard margins."),
("Does it count emoji?", "Emoji count toward the character total. Some platforms count certain emoji as two characters."),
]))

TOOLS.append(dict(
slug="case-converter", cat="text", icon="🔠", name="Case Converter",
short="UPPERCASE, lowercase, Title Case, Sentence case, camelCase and more.",
keywords=["uppercase", "lowercase", "title case", "sentence case", "camelcase", "snake_case", "slug"],
title="Case Converter — Upper, Lower, Title, Sentence & camelCase | Toolboxar",
meta="Convert text to UPPERCASE, lowercase, Title Case, Sentence case, camelCase, snake_case, kebab-case or a URL slug instantly. Free online case changer.",
h1="Case Converter",
sub="Paste text and convert it to any letter case with one click.",
related=["word-counter", "json-formatter", "base64-encoder-decoder", "password-generator"],
ui='<div class="field"><textarea id="t">the QUICK brown fox jumps over the lazy dog. it was a sunny day!</textarea></div><div class="btns" id="bt"></div>',
js="""
var SMALL=/^(a|an|and|as|at|but|by|for|in|nor|of|on|or|so|the|to|up|yet|vs?\\.?)$/i;
function words(s){return s.replace(/([a-z])([A-Z])/g,'$1 $2').toLowerCase().match(/[\\p{L}\\p{N}]+/gu)||[]}
var C={
 'UPPERCASE':function(s){return s.toUpperCase()},'lowercase':function(s){return s.toLowerCase()},
 'Title Case':function(s){var i=0;return s.toLowerCase().replace(/[\\p{L}\\p{N}']+/gu,function(w,o,all){var first=o===0||/[.!?:]\\s*$/.test(all.slice(0,o));return (!first&&SMALL.test(w))?w:w.charAt(0).toUpperCase()+w.slice(1)})},
 'Sentence case':function(s){return s.toLowerCase().replace(/(^\\s*|[.!?]\\s+)(\\p{L})/gu,function(m,a,b){return a+b.toUpperCase()}).replace(/\\bi\\b/g,'I')},
 'Capitalize Each Word':function(s){return s.toLowerCase().replace(/(^|\\s)(\\p{L})/gu,function(m,a,b){return a+b.toUpperCase()})},
 'aLtErNaTiNg':function(s){var k=0;return s.replace(/\\p{L}/gu,function(c){return (k++%2)?c.toUpperCase():c.toLowerCase()})},
 'camelCase':function(s){return words(s).map(function(w,i){return i?w[0].toUpperCase()+w.slice(1):w}).join('')},
 'PascalCase':function(s){return words(s).map(function(w){return w[0].toUpperCase()+w.slice(1)}).join('')},
 'snake_case':function(s){return words(s).join('_')},'kebab-case':function(s){return words(s).join('-')},'CONSTANT_CASE':function(s){return words(s).join('_').toUpperCase()},
 'url-slug':function(s){return s.normalize('NFKD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')}};
Object.keys(C).forEach(function(k){var b=document.createElement('button');b.className='btn ghost';b.type='button';b.textContent=k;b.onclick=function(){TBX.$('t').value=C[k](TBX.$('t').value);TBX.toast('Converted to '+k)};TBX.$('bt').appendChild(b)});
var c=document.createElement('button');c.className='btn';c.textContent='Copy';c.onclick=function(){TBX.copy(TBX.$('t').value)};TBX.$('bt').appendChild(c);
""",
content="""
<h2>How to change text case</h2>
<p>Paste your text into the box and click any case button. The text is converted in place, so you can apply several conversions in a row, then click <b>Copy</b>. Everything runs in your browser.</p>
<h2>Case styles explained</h2>
<ul><li><b>UPPERCASE</b> — every letter capitalized. Used for emphasis, headings and acronyms.</li><li><b>lowercase</b> — every letter small. Handy for fixing text typed with Caps Lock on.</li><li><b>Title Case</b> — major words capitalized; short articles, conjunctions and prepositions (a, and, of, the, to…) stay lowercase unless they start the title. Used for headlines and book titles.</li><li><b>Sentence case</b> — only the first letter of each sentence (and “I”) capitalized, like normal prose.</li><li><b>camelCase</b> and <b>PascalCase</b> — words joined with capital letters, common in JavaScript, Java and C# naming.</li><li><b>snake_case</b> and <b>CONSTANT_CASE</b> — words joined with underscores, common in Python and for constants.</li><li><b>kebab-case</b> and <b>url-slug</b> — words joined with hyphens, used in CSS classes and SEO-friendly URLs. The slug option also removes accents and punctuation.</li></ul>
<h2>Example</h2>
<p>“the quick brown fox” → Title Case: “The Quick Brown Fox” · camelCase: “theQuickBrownFox” · url-slug: “the-quick-brown-fox”.</p>
""",
faq=[
("Does Title Case follow AP or Chicago style?", "It follows the common rule shared by most styles: capitalize major words and leave short articles, conjunctions and prepositions lowercase. Proper nouns inside sentences may need manual fixes."),
("Will Sentence case keep proper nouns capitalized?", "No — it lowercases everything except sentence starts and “I”, so re-capitalize names afterwards."),
]))

UNITS = {
 "length": [("m", "Meters", 1), ("km", "Kilometers", 1000), ("cm", "Centimeters", 0.01), ("mm", "Millimeters", 0.001), ("in", "Inches", 0.0254), ("ft", "Feet", 0.3048), ("yd", "Yards", 0.9144), ("mi", "Miles", 1609.344), ("nmi", "Nautical miles", 1852)],
 "weight": [("kg", "Kilograms", 1), ("g", "Grams", 0.001), ("mg", "Milligrams", 1e-6), ("lb", "Pounds", 0.45359237), ("oz", "Ounces", 0.028349523125), ("st", "Stone", 6.35029318), ("t", "Metric tons", 1000), ("ust", "US tons", 907.18474)],
 "volume": [("l", "Liters", 1), ("ml", "Milliliters", 0.001), ("gal", "US gallons", 3.785411784), ("qt", "US quarts", 0.946352946), ("pt", "US pints", 0.473176473), ("cup", "US cups", 0.2365882365), ("floz", "US fluid ounces", 0.0295735295625), ("tbsp", "Tablespoons", 0.01478676478125), ("tsp", "Teaspoons", 0.00492892159375), ("m3", "Cubic meters", 1000), ("ukgal", "UK gallons", 4.54609)],
 "area": [("m2", "Square meters", 1), ("km2", "Square kilometers", 1e6), ("ft2", "Square feet", 0.09290304), ("in2", "Square inches", 0.00064516), ("yd2", "Square yards", 0.83612736), ("ac", "Acres", 4046.8564224), ("ha", "Hectares", 10000), ("mi2", "Square miles", 2589988.110336)],
 "speed": [("mps", "Meters/second", 1), ("kmh", "Kilometers/hour", 1/3.6), ("mph", "Miles/hour", 0.44704), ("kn", "Knots", 0.514444), ("fps", "Feet/second", 0.3048)],
 "data": [("B", "Bytes", 1), ("KB", "Kilobytes (1000)", 1e3), ("MB", "Megabytes", 1e6), ("GB", "Gigabytes", 1e9), ("TB", "Terabytes", 1e12), ("KiB", "Kibibytes (1024)", 1024), ("MiB", "Mebibytes", 1048576), ("GiB", "Gibibytes", 1073741824), ("bit", "Bits", 0.125), ("Mbit", "Megabits", 125000)],
 "temperature": [("c", "Celsius", None), ("f", "Fahrenheit", None), ("k", "Kelvin", None)],
}
import json as _json
TOOLS.append(dict(
slug="unit-converter", cat="converters", icon="📏", name="Unit Converter",
short="Length, weight, volume, temperature, area, speed and data units.",
keywords=["cm to inches", "kg to lbs", "celsius to fahrenheit", "feet to meters", "ml to oz", "miles to km", "conversion"],
title="Unit Converter — Length, Weight, Temperature, Volume & More | Toolboxar",
meta="Convert cm to inches, kg to lbs, Celsius to Fahrenheit, liters to gallons, square feet to square meters and more. Instant results with full conversion tables.",
h1="Unit Converter",
sub="Convert between metric and US/imperial units — with a quick-reference table.",
related=["bmi-calculator", "calorie-calculator", "percentage-calculator", "fraction-calculator", "salary-to-hourly-calculator", "currency-converter"],
ui=fields(select("cat", "Category", [(k, k.title()) for k in UNITS], "length"), field("v", "Value", "1"), select("from", "From", [], None), select("to", "To", [], None)) +
   '<div class="result" id="out"></div><div class="scroll"><table class="tbl" id="tb"></table></div>',
js="var U=" + _json.dumps(UNITS) + """;
function opts(){var c=TBX.$('cat').value,o=U[c].map(function(u){return '<option value="'+u[0]+'">'+u[1]+' ('+u[0]+')</option>'}).join('');TBX.$('from').innerHTML=o;TBX.$('to').innerHTML=o;var d={length:['cm','in'],weight:['kg','lb'],volume:['l','gal'],area:['m2','ft2'],speed:['kmh','mph'],data:['MB','GB'],temperature:['c','f']}[c];TBX.$('from').value=d[0];TBX.$('to').value=d[1]}
function conv(v,f,t,c){if(c==='temperature'){var k=f==='c'?v+273.15:f==='f'?(v-32)*5/9+273.15:v;return t==='c'?k-273.15:t==='f'?(k-273.15)*9/5+32:k}var F=U[c].find(function(u){return u[0]===f})[2],T=U[c].find(function(u){return u[0]===t})[2];return v*F/T}
function nf(x){return Math.abs(x)>=1e-4&&Math.abs(x)<1e12?(+x.toPrecision(10)).toLocaleString('en-US',{maximumFractionDigits:8}):x.toExponential(6)}
function calc(){var c=TBX.$('cat').value,f=TBX.$('from').value,t=TBX.$('to').value,v=parseFloat(TBX.$('v').value)||0,r=conv(v,f,t,c);
 var name=function(k){return U[c].find(function(u){return u[0]===k})[1]};
 TBX.$('out').innerHTML='<div class="big">'+nf(v)+' '+f+' = '+nf(r)+' '+t+'</div><div class="note">'+name(f)+' → '+name(t)+'</div>';
 var vals=c==='temperature'?[-40,-10,0,10,20,25,30,37,40,100]:[1,2,5,10,20,25,50,100,250,1000];
 TBX.$('tb').innerHTML='<thead><tr><th>'+name(f)+'</th><th>'+name(t)+'</th></tr></thead><tbody>'+vals.map(function(x){return '<tr><td>'+x+' '+f+'</td><td>'+nf(conv(x,f,t,c))+' '+t+'</td></tr>'}).join('')+'</tbody>'}
TBX.$('cat').onchange=function(){opts();calc()};['v','from','to'].forEach(function(i){TBX.$(i).addEventListener('input',calc);TBX.$(i).addEventListener('change',calc)});opts();calc();
""",
content="""
<h2>How to use the unit converter</h2>
<p>Choose a category, type a value and pick the units to convert from and to. The result updates as you type, and the table below shows common values so you can read off several conversions at once — handy for printing or recipes.</p>
<h2>Most popular conversions</h2>
<ul><li><b>Centimeters to inches:</b> divide by 2.54 (1 in = 2.54 cm exactly).</li><li><b>Kilograms to pounds:</b> multiply by 2.20462 (1 lb = 0.45359237 kg exactly).</li><li><b>Celsius to Fahrenheit:</b> °F = °C × 9/5 + 32. So 20 °C = 68 °F and 37 °C = 98.6 °F.</li><li><b>Fahrenheit to Celsius:</b> °C = (°F − 32) × 5/9.</li><li><b>Feet to meters:</b> multiply by 0.3048.</li><li><b>Miles to kilometers:</b> multiply by 1.609344.</li><li><b>Liters to US gallons:</b> divide by 3.78541.</li><li><b>Square feet to square meters:</b> multiply by 0.092903.</li></ul>
<h2>Metric vs US customary units</h2>
<p>Most of the world uses the metric (SI) system, based on powers of 10. The United States mainly uses US customary units such as inches, pounds and gallons. Note that US and UK (imperial) gallons, pints and fluid ounces differ: a UK gallon is about 20% larger than a US gallon.</p>
<h2>Data units: KB vs KiB</h2>
<p>Storage makers use decimal units (1 GB = 1,000,000,000 bytes), while operating systems often show binary units (1 GiB = 1,073,741,824 bytes). That's why a “1 TB” drive appears as about 931 GB on your computer. Internet speeds are measured in megabits per second (Mbit/s); divide by 8 for megabytes per second.</p>
<h2>Accuracy</h2>
<p>Conversions use the exact internationally defined factors (for example the 1959 international yard and pound) and are shown to 10 significant figures.</p>
""",
faq=[
("How many cm is 5 feet 10 inches?", "5 ft 10 in is 70 inches × 2.54 = 177.8 cm."),
("Is a cup the same everywhere?", "No. A US cup is about 236.6 ml, a metric cup is 250 ml and a UK cup was historically 284 ml. This tool uses US cups."),
("How do I convert body temperature?", "Choose Temperature: 98.6 °F equals 37 °C."),
]))
