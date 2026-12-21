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
related=["image-resizer", "image-converter", "heic-to-jpg", "jpg-to-pdf", "pdf-to-jpg"],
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
related=["image-compressor", "image-converter", "heic-to-jpg", "jpg-to-pdf"],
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
related=["heic-to-jpg", "image-compressor", "image-resizer", "jpg-to-pdf", "pdf-to-jpg"],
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
related=["image-converter", "image-compressor", "image-resizer", "jpg-to-pdf"],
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
