from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []
PDFLIB = "https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js"
PDFJS = "https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.min.js"

LIST_JS = """
var items=[];
function render(){var l=TBX.$('files');l.innerHTML='';items.forEach(function(f,i){var r=document.createElement('div');r.className='file-row';
 r.innerHTML=(f.thumb?'<img src="'+f.thumb+'" alt="">':'<span style="font-size:28px">📄</span>')+'<div class="grow">'+TBX.esc(f.file.name)+'<br><small>'+TBX.size(f.file.size)+'</small></div><button class="btn ghost" data-a="up">↑</button><button class="btn ghost" data-a="down">↓</button><button class="btn ghost" data-a="del">✕</button>';
 r.querySelectorAll('button').forEach(function(b){b.onclick=function(){var a=b.dataset.a;if(a==='del')items.splice(i,1);if(a==='up'&&i>0)items.splice(i-1,0,items.splice(i,1)[0]);if(a==='down'&&i<items.length-1)items.splice(i+1,0,items.splice(i,1)[0]);render()}});l.appendChild(r)});
 TBX.$('go').disabled=!items.length}
"""

TOOLS.append(dict(
slug="jpg-to-pdf", cat="pdf", icon="🖼️", name="JPG to PDF Converter",
short="Combine JPG and PNG images into a single PDF.",
keywords=["image to pdf", "png to pdf", "photos to pdf", "convert jpg to pdf"],
title="JPG to PDF Converter — Combine Images into One PDF (Free) | Toolboxar",
meta="Convert JPG, PNG and WebP images to PDF. Reorder pages, choose A4 or Letter size and margins, and download one PDF — all in your browser with no upload.",
h1="JPG to PDF Converter",
sub="Turn photos and scans into a single, neatly laid-out PDF.",
related=["merge-pdf", "compress-pdf", "image-compressor", "heic-to-jpg", "split-pdf", "pdf-to-jpg"],
libs=[PDFLIB],
ui='''<div class="drop" id="drop"><b>Drop JPG / PNG images</b><span>or click to choose · reorder below</span></div><input type="file" id="file" accept="image/*" multiple hidden><div class="files" id="files"></div>''' +
   fields(select("size", "Page size", [("fit", "Fit to image"), ("a4", "A4"), ("letter", "US Letter")], "a4"),
          select("orient", "Orientation", [("auto", "Auto"), ("p", "Portrait"), ("l", "Landscape")], "auto"),
          field("margin", "Margin (pt)", "24")) + buttons(btn("go", "Create PDF")) + RESULT,
js=LIST_JS + """
TBX.dropzone(TBX.$('drop'),TBX.$('file'),function(fs){fs.filter(function(f){return f.type.indexOf('image')===0}).forEach(function(f){items.push({file:f,thumb:URL.createObjectURL(f)})});render()});render();
TBX.$('go').onclick=async function(){var b=this;b.disabled=true;b.textContent='Creating…';try{
 var doc=await PDFLib.PDFDocument.create(),S={a4:[595.28,841.89],letter:[612,792]},m=TBX.num('margin');
 for(const it of items){var img=await TBX.loadImage(it.file),c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(img,0,0);
  var bytes=new Uint8Array(await (await TBX.canvasBlob(c,'image/jpeg',0.92)).arrayBuffer()),e=await doc.embedJpg(bytes),iw=e.width,ih=e.height,sz=TBX.$('size').value,pw,ph;
  if(sz==='fit'){pw=iw+2*m;ph=ih+2*m}else{pw=S[sz][0];ph=S[sz][1];var o=TBX.$('orient').value;if(o==='l'||(o==='auto'&&iw>ih)){var t=pw;pw=ph;ph=t}}
  var sc=Math.min((pw-2*m)/iw,(ph-2*m)/ih,sz==='fit'?1:Infinity),w=iw*sc,h=ih*sc,p=doc.addPage([pw,ph]);p.drawImage(e,{x:(pw-w)/2,y:(ph-h)/2,width:w,height:h})}
 var out=new Blob([await doc.save()],{type:'application/pdf'});TBX.download(out,'images.pdf');
 TBX.$('out').innerHTML='✅ PDF created with '+items.length+' page(s), '+TBX.size(out.size)+'. Your download should start automatically.'}catch(e){TBX.$('out').innerHTML='<span class="err">'+TBX.esc(e.message)+'</span>'}b.disabled=false;b.textContent='Create PDF'};
""",
content="""
<h2>How to convert JPG to PDF</h2>
<ol><li>Drop your images onto the box or click to select them. You can add JPG, PNG, WebP and more.</li><li>Use the ↑ and ↓ buttons to put pages in the right order, and ✕ to remove one.</li><li>Choose a page size: <b>A4</b> or <b>US Letter</b> for printing and forms, or <b>Fit to image</b> to make each page exactly the size of its photo.</li><li>Click <b>Create PDF</b>. Your PDF downloads immediately.</li></ol>
<h2>Why convert images to PDF?</h2>
<ul><li>Many job portals, universities and government sites only accept PDF uploads.</li><li>A single multi-page PDF is easier to email than a dozen separate photos.</li><li>PDFs look the same on every device and print at the right size.</li></ul>
<h2>No upload, no watermark</h2>
<p>The PDF is built in your browser using the open-source pdf-lib library. Your images — often scans of IDs, receipts or signed documents — never leave your device, and there's no watermark or page limit.</p>
<h2>Getting a smaller PDF</h2>
<p>Phone photos can be several megabytes each. If your PDF must be under a size limit, first shrink the photos with the <a href="/image-compressor/">image compressor</a> (for example set a max width of 1600 px), then convert. You can also run the finished file through <a href="/compress-pdf/">Compress PDF</a>.</p>
""",
faq=[
("Is there a limit on the number of images?", "No set limit. Dozens of photos work fine on most computers; very large batches may be slow on phones."),
("Can I convert a PDF back to JPG?", "Yes, with the <a href=\"/pdf-to-jpg/\">PDF to JPG converter</a>. It saves each page as a JPG or PNG image."),
("Why do my pages have white borders?", "That's the margin setting. Set it to 0 for edge-to-edge images."),
]))

TOOLS.append(dict(
slug="merge-pdf", cat="pdf", icon="📎", name="Merge PDF",
short="Combine multiple PDF files into one, in any order.",
keywords=["combine pdf", "join pdf", "pdf merger"],
title="Merge PDF — Combine PDF Files Online Free (No Upload) | Toolboxar",
meta="Merge multiple PDF files into one document. Drag to reorder and download instantly. Runs in your browser — files are never uploaded.",
h1="Merge PDF Files",
sub="Combine several PDFs into one document in the order you choose.",
related=["jpg-to-pdf", "compress-pdf", "image-compressor", "word-counter", "split-pdf", "pdf-to-jpg"],
libs=[PDFLIB],
ui='''<div class="drop" id="drop"><b>Drop PDF files here</b><span>or click to choose · reorder below</span></div><input type="file" id="file" accept="application/pdf,.pdf" multiple hidden><div class="files" id="files"></div>''' + buttons(btn("go", "Merge PDFs")) + RESULT,
js=LIST_JS + """
TBX.dropzone(TBX.$('drop'),TBX.$('file'),function(fs){fs.filter(function(f){return /pdf$/i.test(f.name)||f.type==='application/pdf'}).forEach(function(f){items.push({file:f})});render()});render();
TBX.$('go').onclick=async function(){var b=this;if(items.length<2){TBX.$('out').innerHTML='Add at least two PDFs.';return}b.disabled=true;b.textContent='Merging…';try{
 var out=await PDFLib.PDFDocument.create(),pages=0;
 for(const it of items){var src=await PDFLib.PDFDocument.load(await it.file.arrayBuffer(),{ignoreEncryption:true});var ps=await out.copyPages(src,src.getPageIndices());ps.forEach(function(p){out.addPage(p)});pages+=ps.length}
 var blob=new Blob([await out.save()],{type:'application/pdf'});TBX.download(blob,'merged.pdf');TBX.$('out').innerHTML='✅ Merged '+items.length+' files into one PDF with '+pages+' pages ('+TBX.size(blob.size)+').'}
 catch(e){TBX.$('out').innerHTML='<span class="err">Could not merge: '+TBX.esc(e.message)+'. Password-protected PDFs must be unlocked first.</span>'}b.disabled=false;b.textContent='Merge PDFs'};
""",
content="""
<h2>How to merge PDF files</h2>
<ol><li>Drop two or more PDF files onto the box, or click to choose them.</li><li>Arrange them with the ↑ and ↓ buttons — the top file becomes the first pages of the merged document.</li><li>Click <b>Merge PDFs</b> and the combined file downloads automatically.</li></ol>
<h2>Private PDF merging</h2>
<p>Most online PDF tools upload your documents to their servers. Toolboxar merges files directly in your browser with the open-source pdf-lib library, so contracts, bank statements, medical records and other sensitive documents never leave your computer.</p>
<h2>What's preserved?</h2>
<p>Pages are copied exactly — text stays selectable, and images, fonts and vector graphics keep their original quality. Interactive form fields and bookmarks from the source files may not carry over in every case.</p>
<h2>Common uses</h2>
<ul><li>Combining scanned pages into one application packet.</li><li>Joining an invoice with its receipts or supporting documents.</li><li>Merging chapters or reports into a single file for printing.</li></ul>
""",
faq=[
("Can I merge password-protected PDFs?", "Encrypted PDFs usually need to be unlocked first with the password before they can be merged."),
("Is there a page limit?", "No. Very large files (hundreds of MB) depend on your device's memory."),
("Will merging reduce quality?", "No. Pages are copied as-is without re-compression."),
]))

TOOLS.append(dict(
slug="compress-pdf", cat="pdf", icon="📉", name="Compress PDF",
short="Reduce PDF file size by re-compressing pages in your browser.",
keywords=["reduce pdf size", "shrink pdf", "pdf compressor", "compress pdf to 100kb"],
title="Compress PDF — Reduce PDF File Size Online Free | Toolboxar",
meta="Make PDF files smaller for email and upload limits. Choose a compression level and compress PDFs privately in your browser — no upload required.",
h1="Compress PDF",
sub="Shrink large PDFs — ideal for scanned documents that exceed email or upload limits.",
related=["merge-pdf", "jpg-to-pdf", "image-compressor", "image-resizer", "split-pdf", "pdf-to-jpg"],
libs=[PDFLIB, PDFJS],
ui='''<div class="drop" id="drop"><b>Drop a PDF to compress</b><span>or click to choose a file</span></div><input type="file" id="file" accept="application/pdf,.pdf" hidden>''' +
   fields(select("lvl", "Compression", [("150|0.7", "Recommended (150 DPI)"), ("110|0.55", "Strong (110 DPI)"), ("80|0.45", "Extreme (80 DPI, smallest)"), ("200|0.8", "Light (200 DPI, best quality)")], "150|0.7")) + RESULT,
js="""
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js';
TBX.dropzone(TBX.$('drop'),TBX.$('file'),async function(fs){var f=fs[0];if(!f)return;var o=TBX.$('out');o.innerHTML='Reading PDF…';try{
 var lv=TBX.$('lvl').value.split('|'),dpi=+lv[0],q=+lv[1],buf=await f.arrayBuffer(),pdf=await pdfjsLib.getDocument({data:buf.slice(0)}).promise,out=await PDFLib.PDFDocument.create();
 for(var i=1;i<=pdf.numPages;i++){o.innerHTML='Compressing page '+i+' of '+pdf.numPages+'…<div class="bar"><i style="width:'+(i/pdf.numPages*100)+'%"></i></div>';
  var pg=await pdf.getPage(i),vp1=pg.getViewport({scale:1}),vp=pg.getViewport({scale:dpi/72}),c=document.createElement('canvas');c.width=Math.ceil(vp.width);c.height=Math.ceil(vp.height);
  var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);await pg.render({canvasContext:x,viewport:vp}).promise;
  var jpg=new Uint8Array(await (await TBX.canvasBlob(c,'image/jpeg',q)).arrayBuffer()),e=await out.embedJpg(jpg),p=out.addPage([vp1.width,vp1.height]);p.drawImage(e,{x:0,y:0,width:vp1.width,height:vp1.height})}
 var blob=new Blob([await out.save()],{type:'application/pdf'});
 if(blob.size>=f.size){o.innerHTML='This PDF is already well optimized — compression would make it larger ('+TBX.size(f.size)+' → '+TBX.size(blob.size)+'). Try a stronger level.';return}
 TBX.download(blob,f.name.replace(/\\.pdf$/i,'')+'-compressed.pdf');
 o.innerHTML='✅ '+TBX.size(f.size)+' → <b>'+TBX.size(blob.size)+'</b> ('+Math.round((1-blob.size/f.size)*100)+'% smaller). Download started.'}catch(e){o.innerHTML='<span class="err">Could not compress: '+TBX.esc(e.message)+'</span>'}});
""",
content="""
<h2>How to compress a PDF</h2>
<ol><li>Choose a compression level. <b>Recommended</b> works well for most documents.</li><li>Drop your PDF onto the box or click to choose it.</li><li>The compressed file downloads automatically, and you'll see how much smaller it is.</li></ol>
<h2>How this PDF compressor works</h2>
<p>The tool renders every page in your browser at the resolution you pick (for example 150 DPI) and re-saves it as an optimized JPEG image inside a new PDF. This is extremely effective for <b>scanned documents and photo-heavy PDFs</b>, which are often 5–20 MB and can shrink by 70–90%.</p>
<h2>Choosing a level</h2>
<ul><li><b>Light (200 DPI):</b> high quality for printing.</li><li><b>Recommended (150 DPI):</b> crisp on screen and fine for most printing.</li><li><b>Strong (110 DPI):</b> great for email attachments and upload portals.</li><li><b>Extreme (80 DPI):</b> smallest files, for strict limits such as “under 100 KB”; small text may become harder to read.</li></ul>
<h2>Good to know</h2>
<p>Because pages are converted to images, text in the compressed PDF is no longer selectable or searchable, and links are removed. For text-only PDFs created by Word or similar apps (which are usually already small), the tool will tell you if compression wouldn't help. Your file is processed locally and never uploaded.</p>
""",
faq=[
("How do I compress a PDF to under 100 KB?", "Use the Strong or Extreme level. Results depend on the number of pages and how much detail each page has."),
("Will text stay selectable?", "No — pages are converted to compressed images. Keep your original if you need selectable text."),
("Is my PDF uploaded?", "No. Everything happens in your browser."),
]))

ZIPLIBS = ["/assets/tools/common.js", "/assets/tools/zip.js"]

# ---------------------------------------------------------------- Split PDF
TOOLS.append(dict(
slug="split-pdf", cat="pdf", icon="✂️", name="Split PDF",
short="Split a PDF into separate files or extract the pages you need, in your browser.",
keywords=["extract pdf pages", "separate pdf pages", "pdf splitter", "remove pages from pdf", "save one page of a pdf"],
title="Split PDF: Extract or Separate Pages Free (No Upload)",
meta="Split a PDF into single pages, page ranges or equal parts, or extract chosen pages into a new PDF. Free, no sign-up, and your file never leaves your device.",
h1="Split PDF",
sub="Pull out the pages you need, or cut a long PDF into smaller files.",
related=["merge-pdf", "pdf-to-jpg", "compress-pdf", "jpg-to-pdf", "word-counter"],
libs=[PDFLIB] + ZIPLIBS,
ui='''<div class="drop" id="drop"><b>Drop a PDF to split</b><span>or click to choose a file</span></div><input type="file" id="file" accept="application/pdf,.pdf" hidden><div class="files" id="files"></div>''' +
   fields(select("mode", "How to split", [("extract", "Extract pages into one PDF"), ("ranges", "One PDF per page range"), ("every", "Split every N pages"), ("all", "Every page as its own PDF")], "extract"),
          field("pages", "Pages", "1-3, 5", type="text", hint="Page numbers and ranges, separated by commas. Example: 1-3, 5, 8-"),
          field("n", "Pages per file", "2", step="1")) + buttons(btn("go", "Split PDF")) + RESULT,
js="""
var src=null,name='document',bytes=null;
function show(){var m=TBX.$('mode').value;TBX.$('pages').closest('.field').classList.toggle('hidden',m!=='extract'&&m!=='ranges');TBX.$('n').closest('.field').classList.toggle('hidden',m!=='every')}
function parse(txt,max){var out=[],bad=[];txt.split(/[,;]+/).forEach(function(t){t=t.replace(/\\s+/g,'');if(!t)return;var m=t.match(/^(\\d*)-(\\d*)$/),a,b;
 if(m){a=m[1]?+m[1]:1;b=m[2]?+m[2]:max}else if(/^\\d+$/.test(t)){a=b=+t}else{bad.push(t);return}
 if(a<1||b>max||a>b){bad.push(t);return}var r=[];for(var i=a;i<=b;i++)r.push(i-1);out.push({label:t.indexOf('-')>=0?a+'-'+b:String(a),idx:r})});return {groups:out,bad:bad}}
TBX.dropzone(TBX.$('drop'),TBX.$('file'),async function(fs){var f=fs.filter(function(f){return /pdf$/i.test(f.name)||f.type==='application/pdf'})[0];if(!f)return;var o=TBX.$('out');o.innerHTML='Reading PDF…';
 try{bytes=await f.arrayBuffer();src=await PDFLib.PDFDocument.load(bytes,{ignoreEncryption:true});name=f.name.replace(/\\.pdf$/i,'')||'document';
 TBX.$('files').innerHTML='<div class="file-row"><span style="font-size:28px">📄</span><div class="grow">'+TBX.esc(f.name)+'<br><small>'+src.getPageCount()+' pages · '+TBX.size(f.size)+'</small></div></div>';
 o.innerHTML='Loaded '+src.getPageCount()+' pages. Choose how to split, then click <b>Split PDF</b>.';TBX.$('go').disabled=false}
 catch(e){src=null;o.innerHTML='<span class="err">Could not open this PDF: '+TBX.esc(e.message)+'. Password-protected PDFs must be unlocked first.</span>'}});
async function build(idx){var d=await PDFLib.PDFDocument.create(),ps=await d.copyPages(src,idx);ps.forEach(function(p){d.addPage(p)});return await d.save()}
TBX.$('go').onclick=async function(){var o=TBX.$('out');if(!src){o.innerHTML='Add a PDF first.';return}
 var N=src.getPageCount(),m=TBX.$('mode').value,groups=[];
 if(m==='extract'||m==='ranges'){var p=parse(TBX.$('pages').value,N);if(p.bad.length){o.innerHTML='<span class="err">Check these page numbers: '+TBX.esc(p.bad.join(', '))+'. This PDF has pages 1 to '+N+'.</span>';return}
  if(!p.groups.length){o.innerHTML='<span class="err">Enter the pages you want, for example 1-3, 5.</span>';return}
  if(m==='extract'){var all=[];p.groups.forEach(function(g){all=all.concat(g.idx)});groups=[{label:p.groups.map(function(g){return g.label}).join('_'),idx:all}]}else groups=p.groups}
 else{var n=m==='all'?1:Math.max(1,Math.floor(TBX.num('n')));for(var i=0;i<N;i+=n){var r=[];for(var j=i;j<Math.min(N,i+n);j++)r.push(j);groups.push({label:r.length>1?(i+1)+'-'+(i+r.length):String(i+1),idx:r})}}
 var b=this;b.disabled=true;b.textContent='Splitting…';
 try{var files=[];for(var k=0;k<groups.length;k++){o.innerHTML='Creating file '+(k+1)+' of '+groups.length+'…<div class="bar"><i style="width:'+((k+1)/groups.length*100)+'%"></i></div>';
   files.push({name:name+'-pages-'+groups[k].label+'.pdf',data:await build(groups[k].idx),pages:groups[k].idx.length})}
  if(files.length===1){var bl=new Blob([files[0].data],{type:'application/pdf'});TBX.download(bl,files[0].name);
   o.innerHTML='<div>New PDF created</div><div class="big">'+files[0].pages+' page'+(files[0].pages>1?'s':'')+'</div><div class="note">'+TBX.esc(files[0].name)+' · '+TBX.size(bl.size)+'. Your download should start automatically.</div>'}
  else{var z=FWTools.zip(files.map(function(f){return {name:f.name,data:f.data}}));TBX.download(z,name+'-split.zip');
   o.innerHTML='<div>Split into</div><div class="big">'+files.length+' PDFs</div><div class="note">Downloaded together as '+TBX.esc(name)+'-split.zip ('+TBX.size(z.size)+'). Open the ZIP to find each file.</div><div class="scroll"><table class="tbl"><thead><tr><th>File</th><th>Pages</th></tr></thead><tbody>'+files.map(function(f){return '<tr><td>'+TBX.esc(f.name)+'</td><td>'+f.pages+'</td></tr>'}).join('')+'</tbody></table></div>'}}
 catch(e){o.innerHTML='<span class="err">Could not split: '+TBX.esc(e.message)+'</span>'}b.disabled=false;b.textContent='Split PDF'};
TBX.$('mode').addEventListener('change',show);show();TBX.$('go').disabled=true;
""",
content="""
<h2>How to split a PDF</h2>
<ol>
<li>Drop your PDF onto the box, or click it to choose a file. The page count appears once it's loaded.</li>
<li>Choose how to split it (the four options are explained below) and, if asked, type the pages you want.</li>
<li>Click <b>Split PDF</b>. One new PDF downloads straight away; several new PDFs download together in a single ZIP file.</li>
</ol>
<p>Your original file isn't changed. The new files are built in your browser with the open-source pdf-lib library, so the PDF is never uploaded anywhere. That matters for the documents people split most often: bank statements, payslips, contracts, medical letters and scanned IDs.</p>

<h2>The four ways to split</h2>
<ul>
<li><b>Extract pages into one PDF</b>: keeps only the pages you list, in that order, in a single new file. Use it to send one page of a long contract, or to drop blank and unwanted pages: list every page except the ones you want gone.</li>
<li><b>One PDF per page range</b>: each range you type becomes its own file. <code>1-4, 5-9, 10-</code> turns a scanned stack into three documents.</li>
<li><b>Split every N pages</b>: cuts the PDF into equal parts. With 2 pages per file, a 10-page PDF becomes five 2-page PDFs, which is handy for a batch of two-sided forms.</li>
<li><b>Every page as its own PDF</b>: one file per page.</li>
</ul>

<h2>Writing page numbers</h2>
<p>Separate numbers and ranges with commas. <code>5</code> is page 5, <code>2-6</code> is pages 2 to 6, <code>8-</code> means page 8 to the end and <code>-3</code> means pages 1 to 3. Spaces don't matter. Page numbers are the PDF's own order (the first page is 1), which can differ from the numbers printed on the pages, for example when a report has a cover and roman-numbered pages first.</p>

<h2>Worked example</h2>
<p>Say you have a 12-page file called <i>lease.pdf</i> and a landlord portal wants only the signed pages 1, 2 and 12. Choose <b>Extract pages into one PDF</b>, type <code>1-2, 12</code> and click Split. You get <i>lease-pages-1-2_12.pdf</i> with 3 pages. If instead you type <code>1-6, 7-12</code> with <b>One PDF per page range</b>, you get a ZIP holding <i>lease-pages-1-6.pdf</i> and <i>lease-pages-7-12.pdf</i>, six pages each. With <b>Split every N pages</b> set to 4, the same file becomes three PDFs: pages 1-4, 5-8 and 9-12.</p>

<h2>Tips</h2>
<ul>
<li><b>Upload limits.</b> If a portal limits file size, split the document into parts, or run the pages through <a href="/compress-pdf/">Compress PDF</a> first.</li>
<li><b>Reorder pages.</b> Extract mode keeps the order you type, so <code>3, 1, 2</code> moves page 3 to the front.</li>
<li><b>Put parts back together</b> later, or add pages from another file, with <a href="/merge-pdf/">Merge PDF</a>.</li>
<li><b>Need an image of a page</b> rather than a PDF? Use <a href="/pdf-to-jpg/">PDF to JPG</a>.</li>
</ul>

<h2>What's kept and what isn't</h2>
<p>Pages are copied as they are, so text stays sharp and selectable, and images and fonts keep their quality. Links inside a page usually work, but bookmarks, form-field behaviour and links that jump to pages left out of the new file may not carry over. Password-protected PDFs need to be unlocked with their password before they can be split. Very large files (hundreds of megabytes) depend on your device's memory, so a computer handles them better than a phone.</p>
""",
faq=[
("How do I save just one page of a PDF?", "Choose Extract pages into one PDF, type the page number, for example 4, and click Split PDF. You get a new one-page PDF and your original stays as it was."),
("Can I remove pages from a PDF with this?", "Yes. In extract mode, list the pages you want to keep. For a 10-page PDF without pages 3 and 7, type 1-2, 4-6, 8-10."),
("Why did I get a ZIP file?", "When the split produces more than one PDF, the files are packed into one ZIP so your browser doesn't block several downloads. Open it to get the separate PDFs."),
("Is my PDF uploaded to a server?", "No. The split happens in your browser and the file never leaves your device. The page keeps working offline once it has loaded."),
]))

# ---------------------------------------------------------------- PDF to JPG
TOOLS.append(dict(
slug="pdf-to-jpg", cat="pdf", icon="🖼️", name="PDF to JPG",
short="Convert PDF pages to JPG or PNG images at the resolution you choose.",
keywords=["pdf to image", "pdf to png", "convert pdf to jpeg", "save pdf page as image", "pdf to picture"],
title="PDF to JPG Converter: Save PDF Pages as Images",
meta="Convert each page of a PDF to a JPG or PNG image at 72, 150 or 300 DPI. Download single pages or all of them as a ZIP. Free, private, no upload.",
h1="PDF to JPG Converter",
sub="Turn PDF pages into images you can post, attach to forms or drop into slides.",
related=["jpg-to-pdf", "split-pdf", "compress-pdf", "image-compressor", "image-converter", "image-resizer"],
libs=[PDFJS] + ZIPLIBS,
ui='''<div class="drop" id="drop"><b>Drop a PDF to convert</b><span>or click to choose a file</span></div><input type="file" id="file" accept="application/pdf,.pdf" hidden><div class="files" id="files"></div>''' +
   fields(select("fmt", "Image format", [("jpg", "JPG (smaller files)"), ("png", "PNG (sharp text, larger)")], "jpg"),
          select("dpi", "Resolution", [("72", "72 DPI (screen, smallest)"), ("150", "150 DPI (recommended)"), ("300", "300 DPI (print quality)")], "150"),
          field("pages", "Pages", "", type="text", hint="Leave empty for all pages, or type e.g. 1-3, 5.")) + buttons(btn("go", "Convert to images"), btn("zip", "Download all (ZIP)", True)) + RESULT,
js="""
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js';
var pdf=null,name='document',imgs=[];
function parse(txt,max){var out=[],bad=[];txt=txt.trim();if(!txt){for(var i=1;i<=max;i++)out.push(i);return {pages:out,bad:bad}}
 txt.split(/[,;]+/).forEach(function(t){t=t.replace(/\\s+/g,'');if(!t)return;var m=t.match(/^(\\d*)-(\\d*)$/),a,b;
 if(m){a=m[1]?+m[1]:1;b=m[2]?+m[2]:max}else if(/^\\d+$/.test(t)){a=b=+t}else{bad.push(t);return}
 if(a<1||b>max||a>b){bad.push(t);return}for(var i=a;i<=b;i++)if(out.indexOf(i)<0)out.push(i)});return {pages:out,bad:bad}}
TBX.dropzone(TBX.$('drop'),TBX.$('file'),async function(fs){var f=fs.filter(function(f){return /pdf$/i.test(f.name)||f.type==='application/pdf'})[0];if(!f)return;var o=TBX.$('out');o.innerHTML='Reading PDF…';
 try{pdf=await pdfjsLib.getDocument({data:await f.arrayBuffer()}).promise;name=f.name.replace(/\\.pdf$/i,'')||'document';imgs=[];TBX.$('zip').disabled=true;
 TBX.$('files').innerHTML='<div class="file-row"><span style="font-size:28px">📄</span><div class="grow">'+TBX.esc(f.name)+'<br><small>'+pdf.numPages+' pages · '+TBX.size(f.size)+'</small></div></div>';
 TBX.$('go').disabled=false;TBX.$('go').click()}
 catch(e){pdf=null;o.innerHTML='<span class="err">Could not open this PDF: '+TBX.esc(e.message)+'. Password-protected PDFs must be unlocked first.</span>'}});
TBX.$('go').onclick=async function(){var o=TBX.$('out');if(!pdf){o.innerHTML='Add a PDF first.';return}
 var p=parse(TBX.$('pages').value,pdf.numPages);if(p.bad.length){o.innerHTML='<span class="err">Check these page numbers: '+TBX.esc(p.bad.join(', '))+'. This PDF has pages 1 to '+pdf.numPages+'.</span>';return}
 var fmt=TBX.$('fmt').value,dpi=+TBX.$('dpi').value,mime=fmt==='png'?'image/png':'image/jpeg',b=this;b.disabled=true;TBX.$('zip').disabled=true;imgs.forEach(function(x){URL.revokeObjectURL(x.url)});imgs=[];
 try{for(var k=0;k<p.pages.length;k++){var n=p.pages[k];o.innerHTML='Converting page '+n+' ('+(k+1)+' of '+p.pages.length+')…<div class="bar"><i style="width:'+((k+1)/p.pages.length*100)+'%"></i></div>';
   var pg=await pdf.getPage(n),vp=pg.getViewport({scale:dpi/72}),c=document.createElement('canvas');c.width=Math.round(vp.width);c.height=Math.round(vp.height);
   var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);await pg.render({canvasContext:x,viewport:vp}).promise;
   var bl=await TBX.canvasBlob(c,mime,0.92);imgs.push({name:name+'-page-'+n+'.'+fmt,blob:bl,url:URL.createObjectURL(bl),w:c.width,h:c.height,n:n});c.width=c.height=0}
  var total=imgs.reduce(function(s,i){return s+i.blob.size},0);
  o.innerHTML='<div>Converted</div><div class="big">'+imgs.length+' image'+(imgs.length>1?'s':'')+'</div><div class="note">'+imgs[0].w+' × '+imgs[0].h+' px for page '+imgs[0].n+' at '+dpi+' DPI · '+TBX.size(total)+' in total. Click a page to download it, or use Download all (ZIP).</div>'+
  '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:12px;margin-top:14px">'+imgs.map(function(i){return '<a href="'+i.url+'" download="'+TBX.esc(i.name)+'" style="display:block;text-decoration:none;min-width:0"><img src="'+i.url+'" alt="Page '+i.n+'" style="width:100%;height:auto;border-radius:10px;background:#fff;display:block"><small style="display:block;margin-top:4px">Download page '+i.n+' · '+TBX.size(i.blob.size)+'</small></a>'}).join('')+'</div>';
  TBX.$('zip').disabled=false}
 catch(e){o.innerHTML='<span class="err">Could not convert: '+TBX.esc(e.message)+'</span>'}b.disabled=false};
TBX.$('zip').onclick=async function(){if(!imgs.length)return;var files=[];for(var i=0;i<imgs.length;i++)files.push({name:imgs[i].name,data:new Uint8Array(await imgs[i].blob.arrayBuffer())});TBX.download(FWTools.zip(files),name+'-images.zip')};
TBX.$('go').disabled=true;TBX.$('zip').disabled=true;
""",
content="""
<h2>How to convert a PDF to JPG</h2>
<ol>
<li>Choose the image format and resolution (the defaults suit most uses).</li>
<li>Drop your PDF onto the box or click to choose it. Every page is converted straight away and shown as a preview.</li>
<li>Click a page to download that image, or click <b>Download all (ZIP)</b> to save every page at once.</li>
</ol>
<p>To convert only some pages, type them in the <b>Pages</b> box (for example <code>1-3, 5</code>) and click <b>Convert to images</b> again. You can also change the format or resolution and convert again without reloading the file.</p>
<p>Pages are drawn in your browser by Mozilla's open-source PDF.js, the same engine Firefox uses to show PDFs, so your file is never uploaded.</p>

<h2>Choosing a resolution</h2>
<p>A PDF page is measured in points, 72 to the inch, so the image size in pixels is the page size in inches times the DPI:</p>
<span class="formula">Image width (px) = page width (in) × DPI</span>
<ul>
<li><b>72 DPI</b>: a US Letter page (8.5 × 11 in) becomes 612 × 792 px. Fine for a quick preview or a thumbnail.</li>
<li><b>150 DPI</b>: Letter becomes 1275 × 1650 px and A4 (8.27 × 11.69 in) about 1241 × 1754 px. Text is easy to read on any screen, and files stay a manageable size. Best for most uploads, messages and slides.</li>
<li><b>300 DPI</b>: Letter becomes 2550 × 3300 px. Use it for printing or when you need to zoom into small text or drawings. Files are about four times the size of 150 DPI images.</li>
</ul>

<h2>JPG or PNG?</h2>
<p><b>JPG</b> gives much smaller files and is accepted everywhere, so it's the right choice for photos, scans and most upload forms. <b>PNG</b> is lossless: text, lines and diagrams stay perfectly crisp, but files are bigger. Pick PNG for screenshots of documents with small print or for images you'll edit later. Either way the page background is white.</p>

<h2>Worked example</h2>
<p>A 3-page US Letter invoice converted with the defaults (JPG, 150 DPI) gives three images of 1275 × 1650 px named <i>invoice-page-1.jpg</i> to <i>invoice-page-3.jpg</i>. If an expense form only wants the first page, type <code>1</code> in the Pages box and convert again, then click the preview to download that one image. If the form limits uploads to, say, 500 KB and the image is larger, shrink it with the <a href="/image-compressor/">image compressor</a> or the <a href="/image-resizer/">image resizer</a>.</p>

<h2>Common uses</h2>
<ul>
<li>Posting a page of a menu, flyer or certificate where only images are allowed.</li>
<li>Adding a page to a presentation, document or chat message.</li>
<li>Uploading a document to a form that accepts only JPG or PNG.</li>
<li>Turning images back into a PDF later with <a href="/jpg-to-pdf/">JPG to PDF</a>, or keeping only some pages as a PDF with <a href="/split-pdf/">Split PDF</a>.</li>
</ul>

<h2>Limitations</h2>
<p>Each image is a picture of the page, so the text in it can't be selected or searched. Pages with unusual fonts or effects can look slightly different from Adobe Acrobat, though PDF.js handles nearly all documents well. Password-protected PDFs need their password removed first. Long documents at 300 DPI use a lot of memory; on a phone, convert a few pages at a time.</p>
""",
faq=[
("How do I save one page of a PDF as a JPG?", "Type the page number in the Pages box, for example 2, drop the PDF in and the page is converted at once. Click the preview to download it as a JPG."),
("What DPI should I use for PDF to JPG?", "150 DPI suits screens, uploads and slides: a US Letter page becomes 1275 × 1650 pixels. Use 300 DPI for printing or tiny text, and 72 DPI for small previews."),
("Is the conversion free and private?", "Yes. There's no sign-up, watermark or page limit, and the PDF is converted in your browser, so it never leaves your device."),
("Can I convert the JPG images back to a PDF?", "Yes. Use the JPG to PDF tool to combine images into a single PDF, in whatever order you like."),
]))
