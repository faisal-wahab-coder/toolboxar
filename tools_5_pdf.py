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
related=["merge-pdf", "compress-pdf", "image-compressor", "heic-to-jpg"],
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
("Can I convert a PDF back to JPG?", "That's a different tool — PDF to JPG is coming soon to Toolboxar."),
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
related=["jpg-to-pdf", "compress-pdf", "image-compressor", "word-counter"],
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
related=["merge-pdf", "jpg-to-pdf", "image-compressor", "image-resizer"],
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
