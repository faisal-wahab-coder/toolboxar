from helpers import field, select, fields, buttons, btn, RESULT

TOOLS = []

DROP = lambda accept, label: f'''<div class="drop" id="drop"><b>{label}</b><span>or click to choose files · processed on your device</span></div>
<input type="file" id="file" accept="{accept}" multiple hidden>'''

# shared JS for image batch tools: process(file) -> {blob,name}
IMG_BATCH = """
var list=TBX.$('files');
function addRow(file){var r=document.createElement('div');r.className='file-row';r.innerHTML='<img alt=""><div class="grow">'+TBX.esc(file.name)+'<br><small>'+TBX.size(file.size)+'</small></div><span class="st">Waiting…</span>';list.appendChild(r);return r}
async function run(files){for(const f of files){var r=addRow(f);try{r.querySelector('.st').textContent='Working…';var o=await process(f);r.querySelector('img').src=URL.createObjectURL(o.blob);
 var pct=Math.round((1-o.blob.size/f.size)*100);r.querySelector('small').textContent=TBX.size(f.size)+' → '+TBX.size(o.blob.size)+(o.blob.size<f.size?' ('+pct+'% smaller)':'');
 var b=document.createElement('button');b.className='btn';b.textContent='Download';b.onclick=function(){TBX.download(o.blob,o.name)};r.querySelector('.st').replaceWith(b)}catch(e){r.querySelector('.st').innerHTML='<span class="err">'+TBX.esc(e.message||'Failed')+'</span>'}}}
TBX.dropzone(TBX.$('drop'),TBX.$('file'),run);
function baseName(n){return n.replace(/\\.[^.]+$/,'')}
"""

TOOLS.append(dict(
slug="image-compressor", cat="image", icon="🗜️", name="Image Compressor",
short="Shrink JPG, PNG and WebP files — or compress to a target size like 50 KB.",
keywords=["compress image", "reduce image size", "compress jpg", "image to 50kb", "100kb", "20kb"],
title="Image Compressor — Compress JPG, PNG & WebP to KB (Free) | Toolboxar",
meta="Compress JPG, PNG and WebP images online without uploading. Set the quality or a target file size (20KB, 50KB, 100KB, 200KB). Fast, private and free.",
h1="Image Compressor",
sub="Reduce image file size in your browser — choose a quality level or a target size in KB.",
related=["image-resizer", "crop-image", "image-converter", "heic-to-jpg", "jpg-to-pdf", "pdf-to-jpg"],
ui=DROP("image/*", "Drop images here") + fields(
    select("mode", "Compression mode", [("q", "Quality level"), ("kb", "Target file size")], "q"),
    field("q", "Quality (10–100)", "75"),
    field("kb", "Target size (KB)", "100"),
    select("fmt", "Output format", [("image/jpeg", "JPG (smallest for photos)"), ("image/webp", "WebP"), ("same", "Keep original format")], "image/jpeg"),
    field("maxw", "Max width (px, optional)", "")) + '<div class="files" id="files"></div>',
js=IMG_BATCH + """
async function encode(img,type,q,maxw){var w=img.naturalWidth,h=img.naturalHeight;if(maxw&&w>maxw){h=Math.round(h*maxw/w);w=maxw}
 var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');if(type==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,w,h)}x.drawImage(img,0,0,w,h);return TBX.canvasBlob(c,type,q)}
async function process(f){var img=await TBX.loadImage(f),fmt=TBX.$('fmt').value,type=fmt==='same'?(f.type==='image/png'?'image/png':f.type==='image/webp'?'image/webp':'image/jpeg'):fmt;
 var maxw=parseInt(TBX.$('maxw').value)||0,ext={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[type],blob;
 if(TBX.$('mode').value==='kb'&&type!=='image/png'){var target=TBX.num('kb')*1024,lo=0.05,hi=0.95,best=null;
  for(var i=0;i<8;i++){var mid=(lo+hi)/2,b=await encode(img,type,mid,maxw);if(b.size<=target){best=b;lo=mid}else hi=mid}
  var scale=maxw||img.naturalWidth;while(!best&&scale>64){scale=Math.round(scale*0.8);var b2=await encode(img,type,0.6,scale);if(b2.size<=target)best=b2}
  blob=best||await encode(img,type,0.05,scale)}
 else blob=await encode(img,type,TBX.num('q')/100,maxw);
 return {blob:blob,name:baseName(f.name)+'-compressed.'+ext}}
function vis(){var kb=TBX.$('mode').value==='kb';TBX.$('q').parentNode.style.display=kb?'none':'';TBX.$('kb').parentNode.style.display=kb?'':'none'}TBX.$('mode').onchange=vis;vis();
""",
content="""
<h2>How to compress an image</h2>
<ol><li>Drag and drop one or more images onto the box above, or click to choose them. JPG, PNG, WebP and GIF are supported.</li>
<li>Choose <b>Quality level</b> for general compression, or <b>Target file size</b> to hit an exact limit such as 20 KB, 50 KB, 100 KB or 200 KB.</li>
<li>Optionally set a maximum width — resizing large phone photos is the fastest way to cut file size.</li>
<li>Click <b>Download</b> next to each compressed image.</li></ol>
<p>Change the settings before adding files; each file is compressed as soon as it's added.</p>
<h2>Your images never leave your device</h2>
<p>Unlike many online compressors, Toolboxar compresses images locally in your browser using the HTML Canvas API. Nothing is uploaded to a server, so it's safe for personal photos, ID scans and documents — and it's fast because there's no upload or download wait.</p>
<h2>How “compress to a target size” works</h2>
<p>Government portals, job applications and exam forms often require photos under a strict limit (for example “JPG under 50 KB”). In target-size mode, the compressor repeatedly encodes the image at different quality levels using a binary search to find the highest quality that fits under your limit. If even low quality isn't small enough, it gradually scales the image down until it fits.</p>
<h2>Which format should I use?</h2>
<ul><li><b>JPG</b> — best for photos; smallest files with adjustable quality.</li><li><b>WebP</b> — 25–35% smaller than JPG at similar quality and supported by all modern browsers.</li><li><b>PNG</b> — lossless; best for screenshots, logos and images with transparency. PNG quality can't be adjusted, so resizing is the main way to shrink it.</li></ul>
<h2>Tips</h2>
<ul><li>A quality of 70–80 usually looks identical to the original on screen while cutting size by 50–80%.</li><li>For web pages, images wider than about 2000 px are rarely needed.</li><li>Converting a PNG photo to JPG can reduce its size by 90% or more.</li></ul>
""",
faq=[
("Is there a file size or number limit?", "No fixed limit — it depends on your device's memory. Very large images (over ~50 megapixels) may be slow on phones."),
("Does compression remove EXIF data?", "Yes. Re-encoding through the canvas strips metadata such as camera details and GPS location, which also improves privacy."),
("Why is my PNG not getting smaller?", "PNG is lossless. Switch the output to JPG or WebP, or set a max width to reduce its size."),
("Can I compress an image to exactly 20 KB?", "Choose “Target file size”, enter 20, and the tool will get as close as possible without going over."),
]))

TOOLS.append(dict(
slug="image-resizer", cat="image", icon="📐", name="Image Resizer",
short="Resize images by pixels or percentage, with social media presets.",
keywords=["resize image", "change image size", "pixels", "passport photo size"],
title="Image Resizer — Resize Images by Pixels or Percent | Toolboxar",
meta="Resize JPG, PNG and WebP images to exact pixel dimensions or by percentage, with presets for Instagram, YouTube, Facebook and passport photos. Free and private.",
h1="Image Resizer",
sub="Change image dimensions by pixels or percentage — with presets for social media.",
related=["image-compressor", "crop-image", "rotate-image", "image-converter", "heic-to-jpg", "jpg-to-pdf"],
ui=DROP("image/*", "Drop images to resize") + fields(
    select("preset", "Preset", [("", "Custom"), ("1080x1080", "Instagram post 1080×1080"), ("1080x1350", "Instagram portrait 1080×1350"), ("1080x1920", "Story / Reel 1080×1920"), ("1280x720", "YouTube thumbnail 1280×720"), ("1200x630", "Facebook / Open Graph 1200×630"), ("1500x500", "X (Twitter) header 1500×500"), ("600x600", "US passport 600×600")], ""),
    field("w", "Width (px)", "1200"), field("h", "Height (px)", ""),
    select("fit", "If aspect ratio differs", [("keep", "Keep ratio (fit width)"), ("cover", "Crop to fill"), ("stretch", "Stretch")], "keep"),
    field("pct", "Or scale by % (overrides)", ""),
    select("fmt", "Format", [("image/jpeg", "JPG"), ("image/png", "PNG"), ("image/webp", "WebP")], "image/jpeg")) + '<div class="files" id="files"></div>',
js=IMG_BATCH + """
TBX.$('preset').onchange=function(){if(this.value){var p=this.value.split('x');TBX.$('w').value=p[0];TBX.$('h').value=p[1];TBX.$('fit').value='cover';TBX.$('pct').value=''}};
async function process(f){var img=await TBX.loadImage(f),iw=img.naturalWidth,ih=img.naturalHeight,pct=parseFloat(TBX.$('pct').value),w=parseInt(TBX.$('w').value),h=parseInt(TBX.$('h').value),fit=TBX.$('fit').value;
 var sx=0,sy=0,sw=iw,sh=ih;
 if(pct>0){w=Math.round(iw*pct/100);h=Math.round(ih*pct/100)}
 else if(w&&!h){h=Math.round(ih*w/iw)}else if(h&&!w){w=Math.round(iw*h/ih)}
 else if(w&&h&&fit==='keep'){h=Math.round(ih*w/iw)}
 else if(w&&h&&fit==='cover'){var r=Math.max(w/iw,h/ih);sw=w/r;sh=h/r;sx=(iw-sw)/2;sy=(ih-sh)/2}
 if(!w||!h)throw new Error('Enter a width, height or percentage');
 var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');x.imageSmoothingQuality='high';var t=TBX.$('fmt').value;if(t==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,w,h)}
 x.drawImage(img,sx,sy,sw,sh,0,0,w,h);var b=await TBX.canvasBlob(c,t,0.92);
 return {blob:b,name:baseName(f.name)+'-'+w+'x'+h+'.'+{'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[t]}}
""",
content="""
<h2>How to resize an image</h2>
<ol><li>Choose a preset or type the width and/or height you need in pixels.</li><li>If you enter only one dimension, the other is calculated automatically to keep the original proportions.</li><li>If you enter both and the shape is different from your photo, choose whether to keep the ratio, crop to fill (centered) or stretch.</li><li>Or scale by percentage — for example 50% halves both dimensions.</li><li>Drop your images in and download the results.</li></ol>
<h2>Common image sizes</h2>
<ul><li><b>Instagram:</b> 1080×1080 (square), 1080×1350 (portrait), 1080×1920 (stories and reels).</li><li><b>YouTube thumbnail:</b> 1280×720 (16:9), under 2 MB.</li><li><b>Facebook / LinkedIn link preview (Open Graph):</b> 1200×630.</li><li><b>X (Twitter) header:</b> 1500×500.</li><li><b>US passport photo (digital):</b> square, 600×600 to 1200×1200 pixels.</li></ul>
<p>Platforms update their recommendations from time to time, so check their help pages for the latest specifications.</p>
<h2>Resizing vs compressing</h2>
<p>Resizing changes the number of pixels; compressing changes how efficiently those pixels are stored. Reducing a 4000-pixel-wide phone photo to 1600 pixels cuts the file size dramatically. For an exact KB limit, resize first and then use the <a href="/image-compressor/">image compressor</a>.</p>
<h2>Will resizing reduce quality?</h2>
<p>Making an image smaller keeps it sharp. Making a small image larger (upscaling) can't add detail, so it will look softer. The resizer uses high-quality smoothing for the best result.</p>
""",
faq=[
("Are my photos uploaded?", "No. Resizing happens in your browser and files never leave your device."),
("How do I crop to a square?", "Choose the Instagram post preset or enter equal width and height with “Crop to fill”."),
("Can I resize many images at once?", "Yes — drop multiple files and each is resized with the same settings."),
]))

TOOLS.append(dict(
slug="image-converter", cat="image", icon="🔄", name="Image Converter (JPG, PNG, WebP)",
short="Convert between JPG, PNG and WebP in your browser.",
keywords=["png to jpg", "jpg to png", "webp to jpg", "jpg to webp", "webp to png", "convert image"],
title="Image Converter — PNG to JPG, WebP to JPG, JPG to PNG | Toolboxar",
meta="Convert images between JPG, PNG and WebP online for free. Batch convert without uploading — PNG to JPG, WebP to PNG, JPG to WebP and more.",
h1="Image Converter: JPG ⇄ PNG ⇄ WebP",
sub="Convert images between the most common formats — in bulk, without uploading.",
related=["heic-to-jpg", "image-compressor", "image-resizer", "rotate-image", "jpg-to-pdf", "pdf-to-jpg"],
ui=DROP("image/*", "Drop images to convert") + fields(
    select("fmt", "Convert to", [("image/jpeg", "JPG"), ("image/png", "PNG"), ("image/webp", "WebP")], "image/jpeg"),
    field("q", "Quality for JPG/WebP (10–100)", "90"),
    field("bg", "Background for transparent areas (JPG)", "#ffffff", type="text")) + '<div class="files" id="files"></div>',
js=IMG_BATCH + """
async function process(f){var img=await TBX.loadImage(f),t=TBX.$('fmt').value,c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;var x=c.getContext('2d');
 if(t==='image/jpeg'){x.fillStyle=TBX.$('bg').value||'#fff';x.fillRect(0,0,c.width,c.height)}x.drawImage(img,0,0);
 return {blob:await TBX.canvasBlob(c,t,TBX.num('q')/100),name:baseName(f.name)+'.'+{'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[t]}}
""",
content="""
<h2>How to convert images</h2>
<p>Pick the format you want, then drop one or more images in. Each file is converted instantly and can be downloaded individually. The converter reads JPG, PNG, WebP, GIF (first frame), BMP and SVG — anything your browser can display. For iPhone HEIC photos, use our <a href="/heic-to-jpg/">HEIC to JPG converter</a>.</p>
<h2>JPG vs PNG vs WebP</h2>
<ul><li><b>JPG (JPEG)</b> uses lossy compression that's ideal for photographs. It doesn't support transparency, so transparent areas are filled with the background color you choose.</li><li><b>PNG</b> is lossless and supports transparency — perfect for logos, icons, screenshots and graphics with text. Photos saved as PNG are much larger.</li><li><b>WebP</b> is a modern format from Google that supports both lossy and lossless compression plus transparency, typically producing files 25–35% smaller than JPG.</li></ul>
<h2>Popular conversions</h2>
<ul><li><b>PNG to JPG</b> — shrink large screenshots or photos for email and uploads.</li><li><b>WebP to JPG or PNG</b> — open images saved from websites in older apps that don't support WebP.</li><li><b>JPG to PNG</b> — needed by some editors or when you want a lossless copy for further editing.</li><li><b>JPG/PNG to WebP</b> — speed up your website.</li></ul>
<h2>Private and fast</h2>
<p>Conversion runs entirely in your browser, so your images are never uploaded and there are no limits on how many you convert.</p>
""",
faq=[
("Does converting JPG to PNG improve quality?", "No. It creates a lossless copy of the JPG, but detail lost in the original JPG compression can't be restored."),
("Can I keep transparency?", "Yes, when converting to PNG or WebP. JPG doesn't support transparency."),
("Can I convert animated GIFs?", "Only the first frame is converted."),
]))

TOOLS.append(dict(
slug="heic-to-jpg", cat="image", icon="📱", name="HEIC to JPG Converter",
short="Convert iPhone HEIC photos to JPG or PNG — no upload.",
keywords=["heic to jpg", "heic to png", "iphone photo", "heif"],
title="HEIC to JPG Converter — Convert iPhone Photos Free | Toolboxar",
meta="Convert HEIC and HEIF photos from your iPhone to JPG or PNG in your browser. Batch conversion, no upload, no sign-up and no watermark.",
h1="HEIC to JPG Converter",
sub="Turn iPhone HEIC/HEIF photos into JPG or PNG files that open everywhere.",
related=["image-converter", "image-compressor", "image-resizer", "rotate-image", "crop-image", "jpg-to-pdf"],
libs=["https://cdn.jsdelivr.net/npm/heic2any@0.0.4/dist/heic2any.min.js"],
ui=DROP(".heic,.heif,image/heic,image/heif", "Drop HEIC photos here") + fields(
    select("fmt", "Convert to", [("image/jpeg", "JPG"), ("image/png", "PNG")], "image/jpeg"),
    field("q", "JPG quality (10–100)", "92")) + '<div class="files" id="files"></div>',
js=IMG_BATCH + """
async function process(f){var t=TBX.$('fmt').value;var out=await heic2any({blob:f,toType:t,quality:TBX.num('q')/100});if(Array.isArray(out))out=out[0];
 return {blob:out,name:baseName(f.name)+(t==='image/png'?'.png':'.jpg')}}
""",
content="""
<h2>What is a HEIC file?</h2>
<p>HEIC (High Efficiency Image Container) is the default photo format on iPhones and iPads since iOS 11. It uses the HEIF standard with HEVC compression, so photos take about half the space of JPG at similar quality. The downside: many Windows apps, websites, upload forms and older devices can't open HEIC files.</p>
<h2>How to convert HEIC to JPG</h2>
<ol><li>Transfer your photos to your computer (AirDrop, iCloud Photos, a cable, or email) — or open this page on your iPhone.</li><li>Drop the .heic files onto the box above or click to select them.</li><li>Choose JPG (smaller, universal) or PNG (lossless).</li><li>Download each converted photo.</li></ol>
<h2>Private conversion</h2>
<p>Your photos are decoded with a WebAssembly HEIC decoder that runs inside your browser. They are never uploaded to a server, which matters for personal photos. Large batches may take a few seconds per photo on older phones.</p>
<h2>Stop your iPhone saving HEIC</h2>
<p>On your iPhone open <b>Settings → Camera → Formats</b> and choose <b>Most Compatible</b>. New photos will be saved as JPG. To keep HEIC on the phone but send JPG when sharing, go to <b>Settings → Photos</b> and under “Transfer to Mac or PC” choose <b>Automatic</b>.</p>
""",
faq=[
("Will I lose quality converting HEIC to JPG?", "At quality 90+ the difference is practically invisible. Choose PNG for a lossless result (larger file)."),
("Are Live Photos supported?", "The still image of a Live Photo is converted. The short video part is not included."),
("Does it keep the photo's location data?", "No. Metadata such as GPS location is removed, which is better for privacy when sharing."),
]))

# ---------------------------------------------------------------- Crop image
SAMPLE_IMG_JS = """
function sampleImage(cb){var c=document.createElement('canvas');c.width=1600;c.height=1200;var x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,1200);
 g.addColorStop(0,'#7dd3fc');g.addColorStop(1,'#fef3c7');x.fillStyle=g;x.fillRect(0,0,1600,1200);x.fillStyle='#facc15';x.beginPath();x.arc(1150,330,140,0,7);x.fill();
 x.fillStyle='#4d7c0f';x.beginPath();x.moveTo(0,900);x.quadraticCurveTo(500,600,900,880);x.quadraticCurveTo(1250,1080,1600,820);x.lineTo(1600,1200);x.lineTo(0,1200);x.fill();
 x.fillStyle='#111';x.font='bold 64px sans-serif';x.fillText('Sample photo 1600 x 1200',60,1130);
 c.toBlob(function(b){cb(new File([b],'sample-photo.png',{type:'image/png'}))},'image/png')}
"""

TOOLS.append(dict(
slug="crop-image", cat="image", icon="✂️", name="Crop Image",
short="Crop a photo to an exact size in pixels or to a ratio like 1:1 or 16:9.",
keywords=["crop photo", "crop picture", "crop image to square", "crop to 16:9", "cut image", "trim image"],
title="Crop Image Online: Exact Pixels or Aspect Ratio",
meta="Crop JPG, PNG or WebP images online. Drag the box or type exact pixels, lock a ratio like 1:1, 4:5 or 16:9, then download. Free, and nothing is uploaded.",
h1="Crop Image",
sub="Drag the box or type exact pixels to cut out the part of the picture you need.",
related=["image-resizer", "rotate-image", "image-compressor", "image-converter", "heic-to-jpg"],
ui='''<style>.cp-stage{position:relative;width:fit-content;max-width:100%;margin:18px auto 6px;overflow:hidden;border-radius:12px;touch-action:none;user-select:none;-webkit-user-select:none}.cp-stage[hidden]{display:none}
.cp-stage img{display:block;max-width:100%;max-height:70vh;pointer-events:none}
.cp-box{position:absolute;border:2px solid #a3e635;box-shadow:0 0 0 9999px rgba(0,0,0,.55);cursor:move;touch-action:none}
.cp-box:before,.cp-box:after{content:"";position:absolute;pointer-events:none;border:0 solid rgba(255,255,255,.55)}.cp-box:before{left:0;right:0;top:33.33%;bottom:33.33%;border-width:1px 0}.cp-box:after{top:0;bottom:0;left:33.33%;right:33.33%;border-width:0 1px}
.cp-box i{position:absolute;width:20px;height:20px;background:#a3e635;border:2px solid #111;border-radius:5px;z-index:1}
.cp-box i[data-h=nw]{left:-11px;top:-11px;cursor:nwse-resize}.cp-box i[data-h=ne]{right:-11px;top:-11px;cursor:nesw-resize}.cp-box i[data-h=sw]{left:-11px;bottom:-11px;cursor:nesw-resize}.cp-box i[data-h=se]{right:-11px;bottom:-11px;cursor:nwse-resize}
#cpinfo{display:block;text-align:center;color:var(--muted);margin-bottom:12px}</style>
<div class="drop" id="drop"><b>Drop an image to crop</b><span>or click to choose · JPG, PNG, WebP or GIF · processed on your device</span></div><input type="file" id="file" accept="image/*" hidden>
<div class="cp-stage" id="stage" hidden><img id="pv" alt="Image being cropped"><div class="cp-box" id="box"><i data-h="nw"></i><i data-h="ne"></i><i data-h="sw"></i><i data-h="se"></i></div></div><small id="cpinfo"></small>''' +
   fields(select("ratio", "Aspect ratio", [("free", "Free (any shape)"), ("orig", "Original shape"), ("1:1", "1:1 square"), ("4:5", "4:5 portrait post"), ("3:2", "3:2 photo"), ("4:3", "4:3"), ("16:9", "16:9 widescreen"), ("9:16", "9:16 story / reel")], "free"),
          field("cx", "Left (px)", "0", step="1"), field("cy", "Top (px)", "0", step="1"),
          field("cw", "Width (px)", "0", step="1"), field("ch", "Height (px)", "0", step="1"),
          select("fmt", "Save as", [("same", "Same format as the original"), ("image/jpeg", "JPG"), ("image/png", "PNG"), ("image/webp", "WebP")], "same")) +
   buttons(btn("go", "Crop image"), btn("sample", "Try a sample image", True)) + RESULT,
js=SAMPLE_IMG_JS + """
var img=null,W=0,H=0,fname='image',ftype='image/jpeg',C={x:0,y:0,w:0,h:0},drag=null,url=null,pv=TBX.$('pv'),box=TBX.$('box');
var RAT={free:0,orig:-1,'1:1':1,'4:5':0.8,'3:2':1.5,'4:3':4/3,'16:9':16/9,'9:16':9/16};
function ratio(){var r=RAT[TBX.$('ratio').value];return r===-1?W/H:r}
function fit(){var r=ratio();if(!r){C={x:Math.round(W*0.1),y:Math.round(H*0.1),w:Math.round(W*0.8),h:Math.round(H*0.8)};return}
 if(W/H>r){var w=Math.round(H*r);C={x:Math.round((W-w)/2),y:0,w:w,h:H}}else{var h=Math.round(W/r);C={x:0,y:Math.round((H-h)/2),w:W,h:h}}}
function draw(){if(!img)return;var s=pv.clientWidth/W;box.style.left=C.x*s+'px';box.style.top=C.y*s+'px';box.style.width=C.w*s+'px';box.style.height=C.h*s+'px';
 TBX.$('cx').value=C.x;TBX.$('cy').value=C.y;TBX.$('cw').value=C.w;TBX.$('ch').value=C.h;
 TBX.$('cpinfo').textContent='Original '+W+' × '+H+' px · crop '+C.w+' × '+C.h+' px. Drag the box to move it, or a corner to resize.'}
async function load(f){var o=TBX.$('out'),i;try{i=await TBX.loadImage(f)}catch(e){o.innerHTML='<span class="err">This file could not be opened as an image. Use JPG, PNG, WebP or GIF; convert iPhone HEIC photos to JPG first.</span>';return}
 img=i;W=i.naturalWidth;H=i.naturalHeight;fname=(f.name||'image').replace(/[.][^.]+$/,'')||'image';ftype=f.type||'image/jpeg';o.innerHTML='';
 pv.onload=draw;pv.src=i.src;TBX.$('stage').hidden=false;TBX.$('go').disabled=false;fit();draw()}
TBX.dropzone(TBX.$('drop'),TBX.$('file'),function(fs){if(fs[0])load(fs[0])});
TBX.$('sample').onclick=function(){sampleImage(load)};
box.addEventListener('pointerdown',function(e){if(!img)return;e.preventDefault();box.setPointerCapture(e.pointerId);drag={h:e.target.getAttribute('data-h')||'m',sx:e.clientX,sy:e.clientY,c:{x:C.x,y:C.y,w:C.w,h:C.h}}});
box.addEventListener('pointermove',function(e){if(!drag)return;var s=pv.clientWidth/W,dx=(e.clientX-drag.sx)/s,dy=(e.clientY-drag.sy)/s,c=drag.c,h=drag.h;
 if(h==='m'){C.x=Math.round(Math.min(Math.max(0,c.x+dx),W-c.w));C.y=Math.round(Math.min(Math.max(0,c.y+dy),H-c.h))}
 else{var east=h.indexOf('e')>=0,south=h.indexOf('s')>=0,ax=east?c.x:c.x+c.w,ay=south?c.y:c.y+c.h,maxW=east?W-ax:ax,maxH=south?H-ay:ay,r=ratio();
  var w=Math.min(Math.max(8,east?c.w+dx:c.w-dx),maxW),hh=Math.min(Math.max(8,south?c.h+dy:c.h-dy),maxH);
  if(r){if(Math.abs(dx)>=Math.abs(dy)*r){hh=w/r;if(hh>maxH){hh=maxH;w=hh*r}}else{w=hh*r;if(w>maxW){w=maxW;hh=w/r}}}
  w=Math.round(w);hh=Math.round(hh);C.w=w;C.h=hh;C.x=east?ax:ax-w;C.y=south?ay:ay-hh}
 draw()});
['pointerup','pointercancel'].forEach(function(ev){box.addEventListener(ev,function(){drag=null})});
['cx','cy','cw','ch'].forEach(function(k){TBX.$(k).addEventListener('change',function(){if(!img)return;var r=ratio(),v=Math.round(TBX.num(k));
 if(k==='cw'){C.w=Math.max(1,Math.min(v,W));if(r)C.h=Math.round(C.w/r)}if(k==='ch'){C.h=Math.max(1,Math.min(v,H));if(r)C.w=Math.round(C.h*r)}
 if(k==='cx')C.x=v;if(k==='cy')C.y=v;if(C.w>W){C.w=W;if(r)C.h=Math.round(W/r)}if(C.h>H){C.h=H;if(r)C.w=Math.round(H*r)}
 C.x=Math.max(0,Math.min(C.x,W-C.w));C.y=Math.max(0,Math.min(C.y,H-C.h));draw()})});
TBX.$('ratio').onchange=function(){if(img){fit();draw()}};
window.addEventListener('resize',draw);
TBX.$('go').onclick=async function(){if(!img){TBX.$('out').innerHTML='Add an image first, or try the sample image.';return}
 var f=TBX.$('fmt').value,t=f!=='same'?f:(ftype==='image/png'||ftype==='image/webp'?ftype:(ftype==='image/gif'?'image/png':'image/jpeg')),ext={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[t];
 var c=document.createElement('canvas');c.width=C.w;c.height=C.h;var x=c.getContext('2d');if(t==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,C.w,C.h)}
 x.drawImage(img,C.x,C.y,C.w,C.h,0,0,C.w,C.h);var b=await TBX.canvasBlob(c,t,0.92),name=fname+'-cropped-'+C.w+'x'+C.h+'.'+ext;if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(b);
 TBX.$('out').innerHTML='<div>Cropped image</div><div class="big">'+C.w+' × '+C.h+' px</div><div class="note">Cut from the '+W+' × '+H+' px original, starting '+C.x+' px from the left and '+C.y+' px from the top · '+ext.toUpperCase()+' · '+TBX.size(b.size)+'</div>'+
 '<img src="'+url+'" alt="Cropped result" style="display:block;max-width:100%;max-height:320px;margin:14px 0;border-radius:10px"><button class="btn" id="dl" type="button" style="background:#a3e635;color:#111">Download cropped image</button>';
 TBX.$('dl').onclick=function(){TBX.download(b,name)}};
TBX.$('go').disabled=true;
""",
content="""
<h2>How to crop an image</h2>
<ol>
<li>Drop a photo onto the box above, or click it to choose one. JPG, PNG, WebP and GIF files work; iPhone HEIC photos need converting first with the <a href="/heic-to-jpg/">HEIC to JPG converter</a>.</li>
<li>Pick an <b>aspect ratio</b> if the picture has to be a certain shape, such as a 1:1 profile photo or a 16:9 video thumbnail. Choose <b>Free</b> to crop to any shape.</li>
<li>Drag the lime box to move it, and drag a corner to make it bigger or smaller. For an exact result, type the left and top position, width and height in pixels instead.</li>
<li>Click <b>Crop image</b>, check the preview, then click <b>Download cropped image</b>.</li>
</ol>
<p>The crop is done in your browser with the HTML canvas, so your photo is never uploaded. That makes it safe for ID scans, screenshots of documents and family pictures.</p>

<h2>How the numbers work</h2>
<p>A crop is a rectangle inside the original image, measured in pixels from the top-left corner. <b>Left</b> is how far the rectangle starts from the left edge and <b>Top</b> how far it starts from the top. <b>Width</b> and <b>Height</b> are the size of the new image. Nothing is stretched or resampled: each pixel inside the box is copied as it is, so the cropped part keeps the original sharpness.</p>
<p>When you choose a ratio, the tool first places the largest box of that shape it can fit in the middle of the picture. With a wide photo the box uses the full height; with a tall photo it uses the full width:</p>
<span class="formula">If image width ÷ height &gt; ratio: crop height = image height, crop width = image height × ratio</span>
<p>Changing the width or height of a locked ratio changes the other side to match. Any value that would run past the edge of the picture is pulled back inside it.</p>

<h2>Worked example</h2>
<p>A phone photo is 4000 × 3000 pixels (a 4:3 shape). Choosing <b>1:1 square</b> gives the largest square that fits, 3000 × 3000 px, placed 500 px from the left and 0 px from the top, so 500 px are trimmed from each side. Choosing <b>16:9</b> gives 4000 × 2250 px, starting 375 px from the top. Choosing <b>4:5</b> gives 2400 × 3000 px, starting 800 px from the left. Drag the box to choose which part of the scene you keep, then crop.</p>
<p>The sample image is 1600 × 1200 px. With <b>Free</b> selected the box starts 10% in from each edge, so clicking Crop straight away gives a 1280 × 960 px image cut 160 px from the left and 120 px from the top.</p>

<h2>Common shapes</h2>
<ul>
<li><b>1:1</b>: profile pictures, product photos and square social posts.</li>
<li><b>4:5</b>: the tallest portrait post most photo feeds show in full.</li>
<li><b>16:9</b>: video thumbnails, slides, desktop wallpapers and website banners.</li>
<li><b>9:16</b>: phone stories, reels and short videos.</li>
<li><b>3:2 and 4:3</b>: standard print and camera shapes (3:2 matches 6 × 4 inch prints).</li>
</ul>
<p>For an exact size in pixels, crop to the right shape here first, then scale it with the <a href="/image-resizer/">image resizer</a>. For example, crop to 16:9, then resize to 1280 × 720 px for a video thumbnail. A passport or visa photo usually needs a specific size, head position and background, so check the official rules before you crop one.</p>

<h2>Tips</h2>
<ul>
<li><b>Crop before you compress.</b> Cutting away unwanted areas makes the file smaller, and the <a href="/image-compressor/">image compressor</a> can then bring it under an upload limit such as 100 KB.</li>
<li><b>Straighten first.</b> If the horizon is tilted, rotate the photo by a degree or two with <a href="/rotate-image/">rotate image</a>, then crop away the corners.</li>
<li><b>Keep the format.</b> “Same format as the original” keeps PNG screenshots sharp and photos as JPG. Choose PNG if you need a transparent background to survive; JPG has no transparency, so clear areas turn white.</li>
<li><b>Fine-tune with the boxes.</b> On a phone, drag roughly, then type the exact numbers.</li>
</ul>

<h2>Limitations and privacy</h2>
<p>The download contains only the pixels, so camera details and GPS location stored in the original file are left out. The photo is shown the right way up, as your phone took it, and saved that way. Animated GIFs are saved as a single still frame. Very large images, such as 50-megapixel camera files or long panoramas, depend on your device's memory and can be slow on older phones.</p>
""",
faq=[
("How do I crop a picture into a square?", "Choose the 1:1 square ratio. The tool places the largest square that fits in the middle of the image; drag it over the part you want to keep, then click Crop image."),
("Can I crop to an exact size in pixels?", "Yes. Choose Free, then type the width and height in pixels, and the left and top position where the crop starts. To make the image bigger or smaller afterwards, use the image resizer."),
("Does cropping reduce image quality?", "No. Cropping only removes pixels outside the box; the pixels you keep are copied unchanged. Saving as JPG adds light compression at 92% quality, so choose PNG if you want no loss at all."),
("Is my photo uploaded anywhere?", "No. The image is cropped in your browser and never leaves your device. The page works offline once it has loaded."),
]))

# ---------------------------------------------------------------- Rotate image
TOOLS.append(dict(
slug="rotate-image", cat="image", icon="🔄", name="Rotate Image",
short="Rotate or flip photos by 90°, 180° or any angle, one at a time or in a batch.",
keywords=["rotate photo", "rotate picture", "flip image", "mirror image", "rotate jpg", "straighten photo", "turn image sideways"],
title="Rotate Image Online: 90°, 180° or Any Angle",
meta="Rotate JPG, PNG or WebP images by 90°, 180° or any angle, flip or mirror them, and download one or a whole batch. Free, private, nothing is uploaded.",
h1="Rotate Image",
sub="Turn sideways photos the right way up, straighten a tilted horizon or mirror a picture.",
related=["crop-image", "image-resizer", "image-converter", "heic-to-jpg", "jpg-to-pdf"],
libs=["/assets/tools/common.js", "/assets/tools/zip.js"],
ui='''<style>.ro-prev{display:block;max-width:100%;max-height:340px;margin:18px auto 4px;border-radius:12px;background:repeating-conic-gradient(#e5e5e5 0 25%,#fff 0 50%) 0 0/20px 20px}.ro-prev[hidden]{display:none}#roinfo{display:block;text-align:center;color:var(--muted);margin-bottom:12px}</style>
<div class="drop" id="drop"><b>Drop images to rotate</b><span>or click to choose files · JPG, PNG, WebP or GIF · processed on your device</span></div><input type="file" id="file" accept="image/*" multiple hidden>
<canvas class="ro-prev" id="pv" hidden></canvas><small id="roinfo"></small>''' +
   fields(select("ang", "Rotate", [("90", "90° clockwise"), ("180", "180° (upside down)"), ("270", "90° counter-clockwise"), ("0", "Don't rotate (flip only)"), ("custom", "Custom angle")], "90"),
          field("deg", "Custom angle (degrees, + is clockwise)", "2", step="0.1"),
          select("flip", "Flip", [("none", "No flip"), ("h", "Mirror (flip left to right)"), ("v", "Flip top to bottom"), ("hv", "Both")], "none"),
          select("bg", "Corners on custom angles", [("white", "White"), ("none", "Transparent (saved as PNG)"), ("black", "Black")], "white"),
          select("fmt", "Save as", [("same", "Same format as the original"), ("image/jpeg", "JPG"), ("image/png", "PNG"), ("image/webp", "WebP")], "same")) +
   buttons(btn("go", "Rotate images"), btn("sample", "Try a sample image", True), btn("clear", "Clear", True)) + RESULT,
js=SAMPLE_IMG_JS + """
var files=[],thumb=null,outs=[],pv=TBX.$('pv');
function P(){var a=TBX.$('ang').value,fl=TBX.$('flip').value;return {deg:a==='custom'?TBX.num('deg'):+a,fh:fl==='h'||fl==='hv',fv:fl==='v'||fl==='hv',bg:TBX.$('bg').value}}
function right(d){return ((d%90)+90)%90===0}
function dims(w,h,deg){var m=((deg%360)+360)%360;if(right(m))return (m===90||m===270)?[h,w]:[w,h];var r=deg*Math.PI/180,c=Math.abs(Math.cos(r)),s=Math.abs(Math.sin(r));return [Math.round(w*c+h*s),Math.round(w*s+h*c)]}
function outType(f,p){var t=TBX.$('fmt').value;if(t==='same')t=(f.type==='image/png'||f.type==='image/webp')?f.type:(f.type==='image/gif'?'image/png':'image/jpeg');
 if(p.bg==='none'&&t==='image/jpeg'&&!right(p.deg))t='image/png';return t}
function paint(src,w,h,p,type){var d=dims(w,h,p.deg),c=document.createElement('canvas');c.width=d[0];c.height=d[1];var x=c.getContext('2d');
 if(type==='image/jpeg'||p.bg!=='none'){x.fillStyle=p.bg==='black'?'#000':'#fff';x.fillRect(0,0,d[0],d[1])}
 x.translate(d[0]/2,d[1]/2);x.rotate(p.deg*Math.PI/180);x.scale(p.fh?-1:1,p.fv?-1:1);x.drawImage(src,-w/2,-h/2,w,h);return c}
function vis(){TBX.$('deg').closest('.field').style.display=TBX.$('ang').value==='custom'?'':'none';TBX.$('bg').closest('.field').style.display=TBX.$('ang').value==='custom'?'':'none'}
function preview(){vis();if(!thumb)return;var p=P(),c=paint(thumb.c,thumb.c.width,thumb.c.height,p,'image/png');pv.width=c.width;pv.height=c.height;pv.getContext('2d').drawImage(c,0,0);pv.hidden=false;
 var d=dims(thumb.w,thumb.h,p.deg);TBX.$('roinfo').textContent=files.length+' image'+(files.length>1?'s':'')+' ready · preview of '+files[0].name+': '+thumb.w+' × '+thumb.h+' px becomes '+d[0]+' × '+d[1]+' px'}
async function add(fs){var o=TBX.$('out'),bad=[];for(var i=0;i<fs.length;i++){if(/^image[/]/.test(fs[i].type)||/[.](jpe?g|png|webp|gif|bmp)$/i.test(fs[i].name))files.push(fs[i]);else bad.push(fs[i].name)}
 o.innerHTML=bad.length?'<span class="err">Skipped (not an image): '+TBX.esc(bad.join(', '))+'</span>':'';
 if(!files.length)return;try{var im=await TBX.loadImage(files[0]),k=Math.min(1,700/Math.max(im.naturalWidth,im.naturalHeight)),c=document.createElement('canvas');c.width=Math.round(im.naturalWidth*k);c.height=Math.round(im.naturalHeight*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);
 thumb={c:c,w:im.naturalWidth,h:im.naturalHeight};TBX.$('go').disabled=false;preview()}catch(e){files.shift();o.innerHTML='<span class="err">This file could not be opened as an image. Convert iPhone HEIC photos to JPG first.</span>'}}
TBX.dropzone(TBX.$('drop'),TBX.$('file'),add);
TBX.$('sample').onclick=function(){sampleImage(function(f){add([f])})};
TBX.$('clear').onclick=function(){files=[];thumb=null;outs=[];pv.hidden=true;TBX.$('roinfo').textContent='';TBX.$('out').innerHTML='';TBX.$('go').disabled=true};
['ang','deg','flip','bg'].forEach(function(id){TBX.$(id).addEventListener('input',preview);TBX.$(id).addEventListener('change',preview)});
TBX.$('go').onclick=async function(){var o=TBX.$('out');if(!files.length){o.innerHTML='Add an image first, or try the sample image.';return}
 var p=P(),b=this;b.disabled=true;outs.forEach(function(x){URL.revokeObjectURL(x.url)});outs=[];var errs=[];
 for(var i=0;i<files.length;i++){var f=files[i];o.innerHTML='Rotating '+(i+1)+' of '+files.length+'…<div class="bar"><i style="width:'+((i+1)/files.length*100)+'%"></i></div>';
  try{var im=await TBX.loadImage(f),t=outType(f,p),c=paint(im,im.naturalWidth,im.naturalHeight,p,t),bl=await TBX.canvasBlob(c,t,0.92),ext={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}[t];
   outs.push({name:f.name.replace(/[.][^.]+$/,'')+'-rotated.'+ext,blob:bl,url:URL.createObjectURL(bl),w0:im.naturalWidth,h0:im.naturalHeight,w:c.width,h:c.height});c.width=c.height=0}catch(e){errs.push(f.name)}}
 b.disabled=false;if(!outs.length){o.innerHTML='<span class="err">None of the files could be rotated.</span>';return}var one=outs[0];
 o.innerHTML='<div>'+(outs.length>1?'Rotated':'Rotated image')+'</div><div class="big">'+(outs.length>1?outs.length+' images':one.w+' × '+one.h+' px')+'</div><div class="note">'+(outs.length>1?'Click an image to download it, or download them all as one ZIP.':'From '+one.w0+' × '+one.h0+' px · '+TBX.size(one.blob.size))+(errs.length?' Could not open: '+TBX.esc(errs.join(', '))+'.':'')+'</div>'+
 '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:12px;margin:14px 0">'+outs.map(function(x,i){return '<a href="'+x.url+'" download="'+TBX.esc(x.name)+'" style="display:block;min-width:0;text-decoration:none"><img src="'+x.url+'" alt="Rotated image '+(i+1)+'" style="width:100%;height:110px;object-fit:contain;border-radius:8px;background:#2a2a27;display:block"><small style="display:block;margin-top:4px;overflow-wrap:anywhere">Download '+TBX.esc(x.name)+'</small></a>'}).join('')+'</div>'+
 '<button class="btn" id="dl" type="button" style="background:#a3e635;color:#111">'+(outs.length>1?'Download all (ZIP)':'Download rotated image')+'</button>';
 TBX.$('dl').onclick=async function(){if(outs.length===1){TBX.download(outs[0].blob,outs[0].name);return}var z=[];for(var j=0;j<outs.length;j++)z.push({name:outs[j].name,data:new Uint8Array(await outs[j].blob.arrayBuffer())});TBX.download(FWTools.zip(z),'rotated-images.zip')}};
TBX.$('go').disabled=true;vis();
""",
content="""
<h2>How to rotate an image</h2>
<ol>
<li>Drop one or more pictures onto the box, or click it to choose them. A preview of the first one appears straight away.</li>
<li>Choose <b>90° clockwise</b>, <b>180°</b> or <b>90° counter-clockwise</b>, or pick <b>Custom angle</b> and type any number of degrees. Positive numbers turn the picture clockwise and negative numbers turn it counter-clockwise.</li>
<li>Add a <b>flip</b> if you need a mirror image, for example a selfie with reversed text.</li>
<li>Click <b>Rotate images</b>. Download one image, or all of them together as a ZIP file.</li>
</ol>
<p>Every image in the batch gets the same rotation, so you can fix a whole set of sideways scans in one go. The pictures are processed in your browser with the HTML canvas and are never uploaded.</p>

<h2>What happens to the size</h2>
<p>A quarter turn (90° either way) swaps the width and height and keeps every pixel: nothing is cropped or stretched. A half turn (180°) keeps the same size. For any other angle the picture no longer fits its old rectangle, so the canvas grows to hold the whole rotated image and the empty corners are filled with white, black or transparency:</p>
<span class="formula">New width = W × |cos θ| + H × |sin θ| · New height = W × |sin θ| + H × |cos θ|</span>
<p>Here W and H are the original width and height in pixels and θ is the angle. Each result is rounded to the nearest pixel.</p>

<h2>Worked example</h2>
<p>A 4000 × 3000 px photo turned 90° clockwise becomes 3000 × 4000 px, now in portrait. Turned 180° it stays 4000 × 3000 px. To straighten a horizon that tilts by 2°, choose a custom angle of 2 (or -2 if it tilts the other way): the image becomes 4102 × 3138 px, with thin white wedges in the corners. Crop them off with the <a href="/crop-image/">crop image</a> tool. At 15°, the same photo becomes 4640 × 3933 px, because a bigger angle needs a bigger frame.</p>
<p>The sample image is 1600 × 1200 px, so the default 90° clockwise turn gives 1200 × 1600 px.</p>

<h2>Why photos show up sideways</h2>
<p>Phones and cameras often save a photo in the direction the sensor faces and add an “orientation” tag that tells apps how to turn it. Apps that ignore the tag show the photo sideways or upside down, which is common with older software, some upload forms and email systems. Modern browsers read the tag, so the preview here shows the photo the way it looks on your phone. When you save, the rotation is built into the pixels and the tag is dropped, so the picture looks the same everywhere. If the preview is already upright, choose <b>Don't rotate (flip only)</b> with no flip and click Rotate to save a copy that every app will show correctly.</p>

<h2>Tips</h2>
<ul>
<li><b>Transparent corners</b> need a format that supports transparency, so JPG originals are saved as PNG when you pick Transparent for a custom angle.</li>
<li><b>Quality.</b> Quarter and half turns move pixels without blending them. Custom angles have to blend neighbouring pixels, which softens fine detail very slightly. JPG and WebP files are saved at 92% quality.</li>
<li><b>Scanned documents.</b> Rotate sideways pages here, then combine them into one file with <a href="/jpg-to-pdf/">JPG to PDF</a>.</li>
<li><b>iPhone photos</b> in HEIC format need converting first with the <a href="/heic-to-jpg/">HEIC to JPG converter</a>.</li>
<li><b>Resize afterwards</b> with the <a href="/image-resizer/">image resizer</a> if a site needs a set width.</li>
</ul>

<h2>Limitations</h2>
<p>Animated GIFs are saved as a single still frame. Camera details and location data are not copied into the new file. Very large photos and long batches use a lot of memory, so a phone may be slow with dozens of 12-megapixel images; process them in smaller groups if that happens.</p>
""",
faq=[
("How do I rotate a picture 90 degrees?", "Add the picture, leave Rotate on 90° clockwise (or pick 90° counter-clockwise) and click Rotate images. The width and height swap, so a 4000 × 3000 photo becomes 3000 × 4000."),
("How do I mirror or flip an image?", "Choose Don't rotate (flip only), then set Flip to Mirror (flip left to right) or Flip top to bottom, and click Rotate images."),
("Why is my photo still sideways in another app?", "That app is ignoring the photo's orientation tag. Save a copy here: the rotation is built into the pixels and the tag is removed, so every app shows it the same way."),
("Can I rotate many images at once?", "Yes. Add as many images as you like; they all get the same rotation and flip, and you can download them together as one ZIP file."),
]))
