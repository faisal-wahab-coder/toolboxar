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
related=["merge-pdf", "compress-pdf", "sign-pdf", "image-compressor", "split-pdf", "pdf-to-jpg"],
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
related=["jpg-to-pdf", "compress-pdf", "sign-pdf", "split-pdf", "pdf-to-jpg", "image-compressor"],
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
related=["merge-pdf", "jpg-to-pdf", "image-compressor", "sign-pdf", "split-pdf", "pdf-to-jpg"],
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
related=["merge-pdf", "pdf-to-jpg", "compress-pdf", "jpg-to-pdf", "sign-pdf", "word-counter"],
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

# ---------------------------------------------------------------- Sign PDF
TOOLS.append(dict(
slug="sign-pdf", cat="pdf", icon="✍️", name="Sign PDF",
short="Type, draw or upload your signature and place it on any page of a PDF.",
keywords=["add signature to pdf", "esign pdf", "electronic signature", "sign a document online", "fill and sign pdf", "add date to pdf"],
title="Sign PDF Online Free: Add a Signature, No Upload",
meta="Sign a PDF in your browser: type, draw or upload your signature, drag it into place, add the date or printed name, and download. Free, no sign-up, no upload.",
h1="Sign PDF",
sub="Add your signature, the date and your printed name to a PDF, then download the signed copy.",
related=["merge-pdf", "split-pdf", "jpg-to-pdf", "compress-pdf", "pdf-to-jpg"],
libs=[PDFLIB, PDFJS],
ui='''<style>.sp-step{margin:22px 0 10px;font-weight:700}.sp-step:first-child{margin-top:0}.sp-pane[hidden]{display:none}
#pad{display:block;width:100%;max-width:600px;aspect-ratio:3/1;height:auto;background:#fff;border:2px dashed var(--line);border-radius:14px;touch-action:none;cursor:crosshair}
.sp-nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:14px 0 10px}.sp-nav span{color:var(--muted);font-size:.9rem}
.sp-wrap{max-width:100%;overflow:hidden}.sp-sheet{position:relative;width:fit-content;max-width:100%;margin:0 auto;box-shadow:0 2px 14px rgba(0,0,0,.18);touch-action:none;user-select:none;-webkit-user-select:none}.sp-sheet[hidden]{display:none}
.sp-sheet canvas{display:block;max-width:100%}.sp-layer{position:absolute;inset:0}
.sp-item{position:absolute;outline:2px dashed #65a30d;cursor:move;touch-action:none}.sp-item img{width:100%;height:100%;display:block;pointer-events:none}
.sp-item i{position:absolute;right:-10px;bottom:-10px;width:20px;height:20px;background:#a3e635;border:2px solid #111;border-radius:5px;cursor:nwse-resize}
.sp-item b{position:absolute;right:-10px;top:-12px;width:22px;height:22px;border-radius:50%;background:#111;color:#fff;font:700 14px/22px sans-serif;text-align:center;cursor:pointer}</style>
<p class="sp-step">1. Add your PDF</p>
<div class="drop" id="drop"><b>Drop a PDF to sign</b><span>or click to choose a file · stays on your device</span></div><input type="file" id="file" accept="application/pdf,.pdf" hidden>
<div class="btns" style="margin-top:10px">''' + btn("sample", "Try a sample PDF", True) + '''</div>
<p class="sp-step">2. Make your signature</p>''' +
   fields(select("smode", "Create it by", [("type", "Typing your name"), ("draw", "Drawing it"), ("upload", "Uploading a photo of it")], "type"),
          select("ink", "Ink colour", [("#111111", "Black"), ("#1d3a8a", "Blue")], "#111111")) +
   '<div class="sp-pane" id="p-type">' + fields(field("name", "Your name", "Alex Morgan", type="text"),
          select("font", "Signature style", [("dancing", "Flowing"), ("vibes", "Elegant"), ("caveat", "Handwritten")], "dancing")) + '</div>' +
   '<div class="sp-pane" id="p-draw" hidden><canvas id="pad" width="1200" height="400" aria-label="Signature drawing pad"></canvas><div class="btns" style="margin-top:8px">' + btn("padclear", "Clear drawing", True) + '</div></div>' +
   '<div class="sp-pane" id="p-upload" hidden>' + fields('<div class="field"><label for="sigfile">Signature image</label><input id="sigfile" type="file" accept="image/*"><small>A photo or scan of your signature on white paper.</small></div>',
          select("white", "Remove white background", [("yes", "Yes"), ("no", "No")], "yes")) + '</div>' +
   '<p class="sp-step">3. Place it on the page</p>' +
   fields(field("sdate", "Date", "", type="date"),
          select("dfmt", "Date format", [("us", "December 24, 2026"), ("uk", "24 December 2026"), ("mdy", "12/24/2026"), ("dmy", "24/12/2026"), ("iso", "2026-12-24")], "us"),
          field("txt", "Text (optional)", "", type="text", attrs='placeholder="Printed name, initials, title…"')) +
   buttons(btn("addsig", "Add signature"), btn("adddate", "Add date", True), btn("addtxt", "Add text", True)) +
   '''<div class="sp-nav"><button class="btn ghost" id="prev" type="button" aria-label="Previous page">‹</button><span id="pnum">No PDF yet</span><button class="btn ghost" id="next" type="button" aria-label="Next page">›</button><span>Drag items to move them; drag the lime corner to resize; × removes.</span></div>
<div class="sp-wrap" id="wrap"><div class="sp-sheet" id="sheet" hidden><canvas id="pcv"></canvas><div class="sp-layer" id="layer"></div></div></div>
<p class="sp-step">4. Download</p>''' + buttons(btn("go", "Download signed PDF")) + RESULT,
js="""
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js';
var bytes=null,pdf=null,fname='document',pg=1,items=[],sizes={},task=null,inked=false,drawing=false,last=null,upImg=null,seq=0;
var FONTS={dancing:['Toolboxar Dancing','dancing-script'],vibes:['Toolboxar Vibes','great-vibes'],caveat:['Toolboxar Caveat','caveat']};
function fontReady(k){var f=FONTS[k];if(!f.p)f.p=new FontFace(f[0],'url(/assets/fonts/'+f[1]+'.woff2)').load().then(function(x){document.fonts.add(x);return '"'+f[0]+'", cursive'},function(){return 'cursive'});return f.p}
function ink(){return TBX.$('ink').value}
function trim(c,padding){var x=c.getContext('2d'),d=x.getImageData(0,0,c.width,c.height).data,minX=c.width,minY=c.height,maxX=-1,maxY=-1;
 for(var y=0;y<c.height;y++)for(var i=0;i<c.width;i++)if(d[(y*c.width+i)*4+3]>8){if(i<minX)minX=i;if(i>maxX)maxX=i;if(y<minY)minY=y;if(y>maxY)maxY=y}
 if(maxX<0)return null;var p=padding||6,w=maxX-minX+1+2*p,h=maxY-minY+1+2*p,o=document.createElement('canvas');o.width=w;o.height=h;o.getContext('2d').drawImage(c,minX-p,minY-p,w,h,0,0,w,h);return o}
function textCanvas(text,font,size){var c=document.createElement('canvas'),x=c.getContext('2d');x.font=size+'px '+font;var w=Math.ceil(x.measureText(text).width)+size;c.width=w;c.height=Math.ceil(size*1.8);
 x=c.getContext('2d');x.font=size+'px '+font;x.fillStyle=ink();x.textBaseline='middle';x.fillText(text,size/2,c.height/2);return trim(c,4)}
async function signature(){var m=TBX.$('smode').value;
 if(m==='type'){var n=TBX.$('name').value.trim();if(!n)throw new Error('Type your name first.');return textCanvas(n,await fontReady(TBX.$('font').value),140)}
 if(m==='draw'){if(!inked)throw new Error('Draw your signature in the box first.');var t=trim(TBX.$('pad'),8);if(!t)throw new Error('Draw your signature in the box first.');return t}
 if(!upImg)throw new Error('Choose a photo of your signature first.');var k=Math.min(1,1400/upImg.naturalWidth),c=document.createElement('canvas');c.width=Math.round(upImg.naturalWidth*k);c.height=Math.round(upImg.naturalHeight*k);
 var x=c.getContext('2d');x.drawImage(upImg,0,0,c.width,c.height);if(TBX.$('white').value==='yes'){var im=x.getImageData(0,0,c.width,c.height),d=im.data;
  for(var i=0;i<d.length;i+=4){var l=(d[i]+d[i+1]+d[i+2])/3;if(l>215)d[i+3]=0;else if(l>150)d[i+3]=Math.round(d[i+3]*(215-l)/65)}x.putImageData(im,0,0)}
 return trim(c,6)||c}
function dateText(){var v=TBX.$('sdate').value,p=v.split('-'),y=+p[0],m=+p[1],d=+p[2],M=['January','February','March','April','May','June','July','August','September','October','November','December'][m-1],z=function(n){return (n<10?'0':'')+n};
 return {us:M+' '+d+', '+y,uk:d+' '+M+' '+y,mdy:z(m)+'/'+z(d)+'/'+y,dmy:z(d)+'/'+z(m)+'/'+y,iso:v}[TBX.$('dfmt').value]}
(function(){var t=new Date();TBX.$('sdate').value=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0')})();
function panes(){var m=TBX.$('smode').value;['type','draw','upload'].forEach(function(k){TBX.$('p-'+k).hidden=k!==m})}
TBX.$('smode').onchange=panes;panes();
var pad=TBX.$('pad'),px=pad.getContext('2d');px.lineWidth=7;px.lineCap='round';px.lineJoin='round';
function pt(e){var r=pad.getBoundingClientRect();return [(e.clientX-r.left)*pad.width/r.width,(e.clientY-r.top)*pad.height/r.height]}
pad.addEventListener('pointerdown',function(e){e.preventDefault();pad.setPointerCapture(e.pointerId);drawing=true;last=pt(e);px.fillStyle=ink();px.beginPath();px.arc(last[0],last[1],3.5,0,7);px.fill();inked=true});
pad.addEventListener('pointermove',function(e){if(!drawing)return;var p=pt(e);px.strokeStyle=ink();px.beginPath();px.moveTo(last[0],last[1]);px.lineTo(p[0],p[1]);px.stroke();last=p});
['pointerup','pointercancel','pointerleave'].forEach(function(ev){pad.addEventListener(ev,function(){drawing=false})});
TBX.$('padclear').onclick=function(){px.clearRect(0,0,pad.width,pad.height);inked=false};
TBX.$('sigfile').onchange=async function(){var f=this.files[0];if(!f)return;try{upImg=await TBX.loadImage(f)}catch(e){upImg=null;TBX.$('out').innerHTML='<span class="err">That file could not be opened as an image. Use a JPG or PNG photo of your signature.</span>'}};
async function openPdf(data,name){var o=TBX.$('out');o.innerHTML='Reading PDF…';
 try{await PDFLib.PDFDocument.load(data.slice(0))}catch(e){o.innerHTML='<span class="err">'+(/encrypt/i.test(e.message)?'This PDF is password-protected or locked against changes, so it can\\'t be signed here. Remove the protection with the app that made it, then try again.':'Could not open this PDF: '+TBX.esc(e.message))+'</span>';return}
 try{pdf=await pdfjsLib.getDocument({data:data.slice(0)}).promise}catch(e){o.innerHTML='<span class="err">Could not open this PDF: '+TBX.esc(e.message)+'</span>';return}
 bytes=data;fname=name.replace(/[.]pdf$/i,'')||'document';items=[];sizes={};pg=1;o.innerHTML='';TBX.$('sheet').hidden=false;await show()}
TBX.dropzone(TBX.$('drop'),TBX.$('file'),async function(fs){var f=fs.filter(function(f){return /pdf$/i.test(f.name)||f.type==='application/pdf'})[0];if(!f){TBX.$('out').innerHTML='<span class="err">Choose a PDF file.</span>';return}openPdf(new Uint8Array(await f.arrayBuffer()),f.name)});
TBX.$('sample').onclick=async function(){var d=await PDFLib.PDFDocument.create(),p=d.addPage([612,792]),f=await d.embedFont(PDFLib.StandardFonts.Helvetica),b=await d.embedFont(PDFLib.StandardFonts.HelveticaBold),k=PDFLib.rgb(0.1,0.1,0.1);
 p.drawText('Sample agreement',{x:72,y:700,size:24,font:b,color:k});
 ['This is a sample document for trying the Sign PDF tool.','Add your signature, the date and your printed name below,','then download the signed copy. Nothing is uploaded.'].forEach(function(t,i){p.drawText(t,{x:72,y:650-i*20,size:12,font:f,color:k})});
 p.drawLine({start:{x:72,y:212},end:{x:330,y:212},thickness:1,color:k});p.drawText('Signature',{x:72,y:198,size:10,font:f,color:k});
 p.drawLine({start:{x:72,y:164},end:{x:330,y:164},thickness:1,color:k});p.drawText('Date',{x:72,y:150,size:10,font:f,color:k});
 openPdf(await d.save(),'sample-agreement.pdf')};
async function show(){if(!pdf)return;var p=await pdf.getPage(pg),v1=p.getViewport({scale:1}),cw=Math.min(TBX.$('wrap').clientWidth||600,820),s=cw/v1.width,dpr=Math.min(window.devicePixelRatio||1,2),vp=p.getViewport({scale:s*dpr}),c=TBX.$('pcv');
 if(task){task.cancel();try{await task.promise}catch(e){}}
 c.width=Math.round(vp.width);c.height=Math.round(vp.height);c.style.width=Math.round(v1.width*s)+'px';c.style.height=Math.round(v1.height*s)+'px';var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);
 task=p.render({canvasContext:x,viewport:vp});try{await task.promise}catch(e){}task=null;sizes[pg]={w:v1.width,h:v1.height};
 TBX.$('pnum').textContent='Page '+pg+' of '+pdf.numPages;TBX.$('prev').disabled=pg<=1;TBX.$('next').disabled=pg>=pdf.numPages;layout()}
function layout(){var L=TBX.$('layer');L.innerHTML='';items.filter(function(it){return it.page===pg}).forEach(function(it){var e=document.createElement('div');e.className='sp-item';
 e.innerHTML='<img alt="'+(it.kind==='sig'?'Your signature':'Added text')+'" src="'+it.url+'"><i></i><b role="button" aria-label="Remove">×</b>';place(e,it);
 e.querySelector('b').addEventListener('pointerdown',function(ev){ev.stopPropagation();items=items.filter(function(z){return z!==it});layout()});
 e.addEventListener('pointerdown',function(ev){ev.preventDefault();e.setPointerCapture(ev.pointerId);var rs=ev.target.tagName==='I',sx=ev.clientX,sy=ev.clientY,c={fx:it.fx,fy:it.fy,fw:it.fw,fh:it.fh},LW=L.clientWidth,LH=L.clientHeight,ar=sizes[pg].w/sizes[pg].h;
  function mv(m){var dx=(m.clientX-sx)/LW,dy=(m.clientY-sy)/LH;if(rs){it.fw=Math.min(Math.max(0.03,c.fw+dx),1-it.fx);it.fh=it.fw*ar/it.ar;if(it.fy+it.fh>1){it.fh=1-it.fy;it.fw=it.fh*it.ar/ar}}
   else{it.fx=Math.min(Math.max(0,c.fx+dx),1-it.fw);it.fy=Math.min(Math.max(0,c.fy+dy),1-it.fh)}place(e,it)}
  function up(){e.removeEventListener('pointermove',mv);e.removeEventListener('pointerup',up);e.removeEventListener('pointercancel',up)}
  e.addEventListener('pointermove',mv);e.addEventListener('pointerup',up);e.addEventListener('pointercancel',up)});L.appendChild(e)})}
function place(e,it){e.style.left=it.fx*100+'%';e.style.top=it.fy*100+'%';e.style.width=it.fw*100+'%';e.style.height=it.fh*100+'%'}
function addItem(c,kind,fw){var o=TBX.$('out');if(!pdf){o.innerHTML='Add a PDF first, or try the sample PDF.';return}var ar=sizes[pg].w/sizes[pg].h,iar=c.width/c.height,fh=fw*ar/iar,cap=kind==='sig'?0.12:0.04;
 if(fh>cap){fh=cap;fw=fh*iar/ar}var n=items.filter(function(i){return i.page===pg}).length;
 items.push({id:++seq,page:pg,kind:kind,url:c.toDataURL('image/png'),ar:iar,fw:fw,fh:fh,fx:Math.max(0.03,Math.min(0.12+n*0.03,1-fw)),fy:Math.max(0.03,Math.min(0.68+n*0.09,0.97-fh))});o.innerHTML='';layout()}
TBX.$('addsig').onclick=async function(){try{addItem(await signature(),'sig',0.3)}catch(e){TBX.$('out').innerHTML='<span class="err">'+TBX.esc(e.message)+'</span>'}};
TBX.$('adddate').onclick=function(){if(!TBX.$('sdate').value){TBX.$('out').innerHTML='<span class="err">Choose a date first.</span>';return}addItem(textCanvas(dateText(),'Arial, Helvetica, sans-serif',72),'text',0.25)};
TBX.$('addtxt').onclick=function(){var t=TBX.$('txt').value.trim();if(!t){TBX.$('out').innerHTML='<span class="err">Type the text to add, such as your printed name.</span>';return}addItem(textCanvas(t,'Arial, Helvetica, sans-serif',72),'text',Math.min(0.6,0.022*t.length+0.02))};
TBX.$('prev').onclick=function(){if(pdf&&pg>1){pg--;show()}};TBX.$('next').onclick=function(){if(pdf&&pg<pdf.numPages){pg++;show()}};
var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(show,200)});
TBX.$('go').onclick=async function(){var o=TBX.$('out');if(!pdf){o.innerHTML='Add a PDF first, or try the sample PDF.';return}if(!items.length){o.innerHTML='<span class="err">Add your signature to the page first (step 3).</span>';return}
 var b=this;b.disabled=true;o.innerHTML='Signing…';
 try{var doc=await PDFLib.PDFDocument.load(bytes.slice(0)),cache={},pagesUsed={};
  for(var i=0;i<items.length;i++){var it=items[i],p=await pdf.getPage(it.page),v=p.getViewport({scale:1}),dw=it.fw*v.width,dh=it.fh*v.height,P=v.convertToPdfPoint(it.fx*v.width,it.fy*v.height+dh);
   var img=cache[it.url]||(cache[it.url]=await doc.embedPng(it.url));doc.getPage(it.page-1).drawImage(img,{x:P[0],y:P[1],width:dw,height:dh,rotate:PDFLib.degrees(v.rotation)});pagesUsed[it.page]=1}
  var out=await doc.save(),blob=new Blob([out],{type:'application/pdf'}),name=fname+'-signed.pdf',np=Object.keys(pagesUsed).length;TBX.download(blob,name);
  o.innerHTML='<div>Signed PDF ready</div><div class="big">'+items.length+' item'+(items.length>1?'s':'')+' on '+np+' page'+(np>1?'s':'')+'</div><div class="note">Saved as '+TBX.esc(name)+' · '+TBX.size(blob.size)+'. Your download should start automatically; the original file is unchanged.</div><div class="btns" style="margin-top:14px"><button class="btn" id="dl" type="button" style="background:#a3e635;color:#111">Download signed PDF again</button></div>';
  TBX.$('dl').onclick=function(){TBX.download(blob,name)}}
 catch(e){o.innerHTML='<span class="err">Could not sign this PDF: '+TBX.esc(e.message)+'</span>'}b.disabled=false};
fontReady('dancing');
""",
content="""
<h2>How to sign a PDF</h2>
<ol>
<li><b>Add your PDF.</b> Drop it onto the box or click to choose it. The first page appears below. Use the arrows to move between pages.</li>
<li><b>Make your signature.</b> Type your name and pick a style, draw it with your finger or mouse, or upload a photo of your signature on white paper.</li>
<li><b>Place it.</b> Go to the right page and click <b>Add signature</b>. Drag it onto the signature line and drag the lime corner to make it bigger or smaller. Add the date and your printed name the same way. The × removes an item.</li>
<li><b>Download.</b> Click <b>Download signed PDF</b>. You get a new file ending in <i>-signed.pdf</i>; your original stays as it was.</li>
</ol>
<p>Everything happens in your browser: the page is shown with Mozilla's PDF.js and the signed copy is written with the open-source pdf-lib library. Your contract, lease or form is never uploaded, and there's no account, watermark or page limit.</p>

<h2>Three ways to create a signature</h2>
<ul>
<li><b>Type</b> your name and choose a flowing, elegant or handwritten style. Quick, and always neat.</li>
<li><b>Draw</b> it in the box. On a phone or tablet this is closest to your real signature. Draw it large: it is trimmed and scaled down when you place it, so it stays smooth.</li>
<li><b>Upload</b> a photo or scan of your signature on plain white paper. With <b>Remove white background</b> on, the paper becomes transparent, so only the ink shows on the document. Good, even light and dark ink give the cleanest result.</li>
</ul>
<p>Black is the usual choice. Some offices prefer blue, because it makes a printed original easy to tell apart from a photocopy.</p>

<h2>Worked example</h2>
<p>Click <b>Try a sample PDF</b> to load a one-page US Letter agreement (8.5 × 11 inches, 612 × 792 points). With the name <i>Alex Morgan</i> typed in, click <b>Add signature</b>: it lands in the lower part of the page at 30% of the page width, which is 183.6 points, about 2.55 inches or 6.5 cm wide. It sits on the signature line; click <b>Add date</b> and the date appears on the line below it. On your own documents, drag each item onto the right line. Click <b>Download signed PDF</b> and you get <i>sample-agreement-signed.pdf</i>, with “2 items on 1 page” shown in the result. On an A4 page (595 × 842 points), the same signature starts about 6.3 cm wide.</p>

<h2>Is a signature added this way legally valid?</h2>
<p>For most everyday documents, yes. In the United States, the federal ESIGN Act and the Uniform Electronic Transactions Act (UETA), adopted by almost every state, say a signature or contract can't be refused legal effect just because it is electronic. In the European Union, the eIDAS regulation says the same about simple electronic signatures, and many other countries have similar laws. What matters in practice is that the signer meant to sign, agreed to do business electronically and that a copy of the signed record is kept.</p>
<p>There are exceptions. Wills, some family-law and court papers, notarised documents and certain official forms may need ink on paper, a witness, or a stronger certificate-based digital signature. Banks, governments and employers can also set their own rules. If the document is important and you are unsure, ask the person or office that sent it. This page is general information, not legal advice.</p>

<h2>Electronic signature vs digital signature</h2>
<p>This tool adds an <b>electronic signature</b>: an image of your signature placed on the page, the same thing you'd get by printing, signing and scanning, without the printer. A <b>digital signature</b> is different: it uses a certificate to seal the file, and PDF readers show a warning if anything changes after signing. Contracts that need a full audit trail, ID checks or certificate seals need a dedicated e-signature service or a digital ID. For forms, leases, permission slips, invoices and most agreements between people and small businesses, a placed signature is what's normally expected.</p>

<h2>Tips</h2>
<ul>
<li><b>Several pages to sign or initial?</b> Move to each page and click Add signature again, or type your initials in the text box and add them to every page.</li>
<li><b>Send one file back.</b> If you received several PDFs, join them first with <a href="/merge-pdf/">Merge PDF</a>, or keep only the signed pages with <a href="/split-pdf/">Split PDF</a>.</li>
<li><b>Paper form?</b> Photograph it, turn the photos into a PDF with <a href="/jpg-to-pdf/">JPG to PDF</a>, then sign it here.</li>
<li><b>Upload limit?</b> Shrink the signed file with <a href="/compress-pdf/">Compress PDF</a>, or save a page as an image with <a href="/pdf-to-jpg/">PDF to JPG</a>.</li>
</ul>

<h2>Limitations</h2>
<p>Items are drawn on top of the page, so they don't fill in interactive form fields (type in those with your PDF reader first, then sign here). Password-protected or change-locked PDFs have to be unlocked by their owner before they can be signed. Signing doesn't add a certificate, a timestamp or an audit trail. Signing a PDF that already has a certificate-based digital signature will make readers report that the document changed after that signature.</p>
""",
faq=[
("How do I add my signature to a PDF for free?", "Drop the PDF in, type, draw or upload your signature, click Add signature, drag it onto the line and click Download signed PDF. There's no sign-up, watermark or upload."),
("Is an electronic signature on a PDF legally binding?", "For most everyday agreements, yes: US law (the ESIGN Act and UETA) and the EU's eIDAS rules don't let a signature be refused just because it's electronic. Wills, notarised papers and some official forms are exceptions."),
("Can I sign a PDF on my phone?", "Yes. Open this page on your phone, choose Drawing it, sign with your finger, then place the signature on the page and download the signed PDF."),
("Can I add the date and my printed name too?", "Yes. Pick the date and a format, click Add date, then type your printed name or initials in the text box and click Add text. Drag each one into place."),
("Is my document uploaded to a server?", "No. The PDF is opened and signed inside your browser and never leaves your device."),
]))
