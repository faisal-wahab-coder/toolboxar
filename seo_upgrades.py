# Per-tool SEO upgrades, merged into each tool by build.py (apply_upgrades).
# Started 31 Dec 2026. Each entry is based on Google autocomplete wording for the tool
# (what people type around it: devices, size targets, audiences, spreadsheet formulas).
# Keys: title, meta, h1, sub, ui_add (appended inside #tool), js_add, content_add (after the
# existing article text), faq_add (list of (question, answer)).
# Rules: only describe what the tool really does; check every number; one upgrade batch
# of at most 5 existing tools per scheduled run (see the SEO Playbook).

UP = {}

UP["merge-pdf"] = dict(
    content_add="""
<h2>Merge PDFs on Mac, Windows, iPhone and Android</h2>
<p>This page works the same way in any modern browser, so you can merge PDF files on a computer, tablet or phone without installing anything. If you prefer a built-in app:</p>
<ul>
<li><b>Mac:</b> open the first PDF in Preview, choose <b>View → Thumbnails</b>, drag the other PDFs into the sidebar where their pages should go, then use <b>File → Export as PDF</b>.</li>
<li><b>iPhone and iPad:</b> in the Files app, tap <b>Select</b>, choose the PDFs, tap the <b>More (•••)</b> button and choose <b>Create PDF</b>. The combined file is saved in the same folder.</li>
<li><b>Windows and Android:</b> neither has a built-in way to combine PDFs, so use this page in Edge, Chrome, Firefox or Samsung Internet.</li>
</ul>
<h2>Merge PDFs without Adobe Acrobat</h2>
<p>The free Adobe Acrobat Reader app can open and sign PDFs, but combining files is part of the paid Acrobat versions. Toolboxar merges PDFs into one file for free, with no account, no watermark and no upload.</p>
<h2>Example</h2>
<p>You need to send a job application as one file: a 1-page cover letter, a 2-page CV and a 1-page certificate. Drop all three PDFs, move the cover letter to the top with ↑, then the CV, then the certificate, and click <b>Merge PDFs</b>. You get one 4-page PDF in exactly that order. If it is over the portal's size limit, run it through <a href="/compress-pdf/">Compress PDF</a>.</p>
""",
    faq_add=[
        ("How do I merge PDF files on my phone?", "Open this page in your phone's browser, tap the box to choose the PDFs, put them in order and tap Merge PDFs. On iPhone you can also use the Files app: Select the PDFs, tap More and choose Create PDF."),
        ("Can I merge JPG images and PDFs together?", "First turn the images into a PDF with the <a href=\"/jpg-to-pdf/\">JPG to PDF converter</a>, then merge that PDF with your other PDF files here."),
    ],
)

UP["compress-pdf"] = dict(
    content_add="""
<h2>Compress a PDF to 100 KB, 200 KB or 1 MB</h2>
<p>Job portals, visa and university applications often cap uploads at 100 KB, 200 KB, 1 MB or 2 MB. To get under a limit:</p>
<ol>
<li>Start with <b>Recommended</b> and check the new size shown after compression.</li>
<li>Still too big? Try <b>Strong</b>, then <b>Extreme</b>. Open the result and make sure the text is still readable.</li>
<li>Every page adds to the size, so remove pages you don't need with <a href="/split-pdf/">Split PDF</a> before compressing.</li>
<li>If the PDF was made from phone photos, shrink the photos first with the <a href="/image-compressor/">image compressor</a> and rebuild the PDF with <a href="/jpg-to-pdf/">JPG to PDF</a>.</li>
</ol>
<h2>Compress a PDF on Mac or phone</h2>
<p>On a Mac, Preview can also shrink a PDF: <b>File → Export</b>, then choose <b>Reduce File Size</b> under Quartz Filter. It gives you no control over quality and often blurs scans heavily, so compare the result. On iPhone and Android, open this page in your browser and choose the PDF from your files; it works the same way as on a computer.</p>
""",
    faq_add=[
        ("How do I reduce a PDF's file size on Mac?", "Use this page in Safari or Chrome, or open the PDF in Preview and choose File → Export with the Reduce File Size Quartz filter. This page lets you pick the quality level; Preview does not."),
        ("Why can't I get my PDF small enough?", "Many pages, or pages with photos, add up. Try Extreme, remove pages you don't need with Split PDF, or check whether the portal accepts several smaller files."),
    ],
)

UP["jpg-to-pdf"] = dict(
    content_add="""
<h2>Combine multiple JPGs into one PDF on iPhone or Android</h2>
<p>Open this page on your phone, tap the box and select the photos from your gallery. They are added as pages in the order you choose, and the finished PDF downloads to your phone. Built-in options also exist:</p>
<ul>
<li><b>iPhone:</b> save the photos to the Files app, tap <b>Select</b>, choose them, tap <b>More (•••)</b> and <b>Create PDF</b>.</li>
<li><b>Android:</b> in Google Photos, open a photo, tap <b>⋮ → Print</b> and choose <b>Save as PDF</b> as the printer. This works one photo at a time, so for several photos this page is quicker.</li>
</ul>
<h2>Example</h2>
<p>To submit three photographed receipts as one expense claim, drop the three JPGs, choose <b>A4</b> (or <b>US Letter</b>), leave the orientation on <b>Auto</b> and click <b>Create PDF</b>. You get a 3-page PDF with each receipt centered on its own page, ready to attach to an email or upload to an expense system.</p>
""",
    faq_add=[
        ("How do I combine multiple JPGs into one PDF?", "Drop all the JPG files onto the box at once, put them in order with the arrows, and click Create PDF. Each image becomes one page of the same PDF."),
        ("Can I convert PNG or WebP images to PDF too?", "Yes. The converter accepts JPG, PNG, WebP and other formats your browser can display, and you can mix them in one PDF."),
    ],
)

UP["heic-to-jpg"] = dict(
    content_add="""
<h2>Convert HEIC to JPG on Mac, Windows and Android</h2>
<ul>
<li><b>Mac:</b> open the photo in Preview and choose <b>File → Export</b>, then pick JPEG. In the Photos app, <b>File → Export</b> can save several photos as JPEG at once.</li>
<li><b>Windows 10 and 11:</b> the Photos app opens HEIC files once Microsoft's HEIF Image Extensions are installed from the Microsoft Store, but it doesn't batch-convert them. Drop the files on this page instead.</li>
<li><b>Android:</b> many recent phones can display HEIC photos, but upload forms and older apps often reject them. Open this page in your browser and choose the files.</li>
<li><b>iPhone:</b> open this page in Safari and choose the photos. To stop new photos being saved as HEIC, see the camera setting above.</li>
</ul>
<h2>Example</h2>
<p>A visa portal rejects your passport photo because it is a .heic file from your iPhone. Drop it on the box, keep <b>JPG</b> and the default quality, and download the converted photo. It keeps the same width and height in pixels, and the portal now accepts it. If the portal also has a size limit, run the JPG through the <a href="/image-compressor/">image compressor</a>.</p>
""",
    faq_add=[
        ("How do I convert HEIC to JPG on Windows?", "Drop the HEIC files on this page in Edge or Chrome and download the JPGs. Windows' Photos app can open HEIC with Microsoft's HEIF extension, but it doesn't convert files in bulk."),
        ("Can I convert many HEIC photos at once?", "Yes. Choose or drop several HEIC files together; each one is converted on your device and can be downloaded."),
    ],
)

UP["image-converter"] = dict(
    content_add="""
<h2>Other ways to convert an image to JPG</h2>
<ul>
<li><b>Windows:</b> open the image in Paint and choose <b>File → Save as → JPEG picture</b>. This works one file at a time.</li>
<li><b>Mac:</b> open the image in Preview and choose <b>File → Export</b>, then pick JPEG, PNG or HEIC.</li>
<li><b>Any device:</b> drop one or many files here and pick the format. This is the quickest way to convert a whole folder of WebP or PNG images.</li>
</ul>
<h2>What this converter doesn't do</h2>
<p>To turn images into a PDF document, use <a href="/jpg-to-pdf/">JPG to PDF</a>. Converting a photo into an SVG vector (tracing) or into editable text (OCR) needs different software; this converter changes the file format but keeps the picture as pixels.</p>
<h2>Example</h2>
<p>You saved a product photo from a website and it is a .webp file your editing app won't open. Choose <b>JPG</b>, keep quality at the default, drop the file and download it. The JPG has the same pixel dimensions and opens in any app. If the image had a transparent background, it is filled with the background color you picked.</p>
""",
    faq_add=[
        ("How do I convert an image to PDF?", "Use the <a href=\"/jpg-to-pdf/\">JPG to PDF converter</a>: it turns one or more JPG, PNG or WebP images into a PDF with one image per page."),
        ("Can I convert an image to SVG here?", "No. SVG is a vector format, and turning a photo into vectors needs tracing software. This tool converts between JPG, PNG and WebP."),
    ],
)

UP["image-resizer"] = dict(
    content_add="""
<h2>Resize an image to 20 KB, 50 KB, 100 KB or 1 MB</h2>
<p>Upload forms often set a limit in KB or MB, which is file size, not pixels. Fewer pixels make a smaller file, so the quickest route is:</p>
<ol>
<li>Resize here to the pixel size the form asks for, or to a smaller width such as 800 px.</li>
<li>Open the <a href="/image-compressor/">image compressor</a>, choose <b>Target file size</b> and enter the limit, for example 20, 50, 100 or 200 KB. It gets as close as it can without going over.</li>
</ol>
<h2>Popular exact sizes</h2>
<ul>
<li><b>1920 × 1080:</b> Full HD, used for desktop wallpapers, slides and video thumbnails.</li>
<li><b>3000 × 3000:</b> square cover art, the size music distributors commonly ask for.</li>
<li><b>Square (for example 1080 × 1080):</b> enter the same width and height and choose <b>Crop to fill</b> so the photo isn't squashed.</li>
</ul>
<h2>Example</h2>
<p>A 4032 × 3024 photo from a phone is too large for a website. Type <b>1600</b> as the width, leave the height empty and keep the ratio. The result is 1600 × 1200 pixels, with the same proportions and a much smaller file.</p>
""",
    faq_add=[
        ("How do I resize an image to 100 KB?", "Resize it to the pixel size you need here, then use the image compressor's Target file size mode and enter 100. Pixels and KB are different things, so most images need both steps."),
        ("How do I make an image 1920 × 1080?", "Enter 1920 as the width and 1080 as the height. If your photo isn't 16:9, choose Crop to fill to trim the edges, or Keep ratio to avoid cropping."),
    ],
)

UP["word-counter"] = dict(
    content_add="""
<h2>Word count in Google Docs, Microsoft Word and PDFs</h2>
<ul>
<li><b>Google Docs:</b> <b>Tools → Word count</b>, or press <b>Ctrl+Shift+C</b> (<b>⌘+Shift+C</b> on Mac). Tick “Display word count while typing” to keep it on screen.</li>
<li><b>Microsoft Word:</b> the word count is shown in the status bar at the bottom left; click it, or use <b>Review → Word Count</b>, for characters and paragraphs.</li>
<li><b>PDF:</b> open the PDF, select all the text (<b>Ctrl+A</b> or <b>⌘+A</b>), copy it and paste it here. Scanned PDFs are pictures of text, so they have no words to copy.</li>
</ul>
<p>Counts can differ slightly between apps because each one treats hyphenated words, numbers and footnotes in its own way. If a teacher or editor sets a limit, check which tool they use.</p>
<h2>Example</h2>
<p>Paste a 300-word essay and the counter shows 300 words and a reading time of about 1¼ minutes (300 ÷ 238 words per minute). Read aloud at 150 words per minute, it takes 2 minutes, which is useful for timing a speech.</p>
""",
    faq_add=[
        ("How do I count the words in a PDF?", "Open the PDF, select all the text, copy it and paste it into the box above. If nothing gets selected, the PDF is a scan and has no text layer."),
        ("How many words is a 5-minute speech?", "At a typical speaking pace of about 150 words per minute, a 5-minute speech is around 750 words. Paste your draft to see its speaking time."),
    ],
)

UP["age-calculator"] = dict(
    content_add="""
<h2>Age formula in Excel and Google Sheets</h2>
<p>With the date of birth in cell A2, these formulas work in both Excel and Google Sheets:</p>
<ul>
<li>Age in completed years: <code>=DATEDIF(A2, TODAY(), "Y")</code></li>
<li>Extra months after the last birthday: <code>=DATEDIF(A2, TODAY(), "YM")</code></li>
<li>Extra days after the last full month: <code>=DATEDIF(A2, TODAY(), "MD")</code></li>
</ul>
<p>Replace <code>TODAY()</code> with a cell holding another date to get the age on that date. Microsoft notes that the "MD" option can give wrong results in some months, so check the days against this calculator.</p>
<h2>Age by birth year only</h2>
<p>If you only know the year, subtract it from the current year. That is the age the person reaches on their birthday this year; before the birthday they are one year younger.</p>
""",
    faq_add=[
        ("How do I calculate age in Excel?", "Use =DATEDIF(A2, TODAY(), \"Y\") with the date of birth in A2. Add \"YM\" and \"MD\" versions of the formula for the extra months and days."),
        ("How do I find my age between two dates?", "Enter the date of birth, then set “Age on this date” to the second date instead of today. The calculator shows the exact years, months and days between them."),
    ],
)

UP["bmi-calculator"] = dict(
    title="BMI Calculator for Women & Men (kg/cm or lb/ft)",
    content_add="""
<h2>BMI for women and men</h2>
<p>For adults (age 20 and over in the CDC's guidance), the same BMI categories apply to women and men, so you don't need a separate calculator. At the same BMI, women usually carry more body fat than men, which is one reason doctors also look at waist size.</p>
<h2>BMI for kids and teens</h2>
<p>For ages 2 to 19, BMI is compared with children of the same age and sex on CDC growth charts and reported as a percentile:</p>
<ul>
<li><b>Below the 5th percentile:</b> underweight</li>
<li><b>5th to below the 85th:</b> healthy weight</li>
<li><b>85th to below the 95th:</b> overweight</li>
<li><b>95th percentile and above:</b> obesity</li>
</ul>
<p>This calculator uses the adult categories, so ask a pediatrician or use the CDC's child and teen BMI calculator for anyone under 20.</p>
<h2>BMI for Asian adults</h2>
<p>A WHO expert consultation (2004) found that health risks rise at lower BMI in many Asian populations and suggested extra action points at <b>23</b> (increased risk) and <b>27.5</b> (high risk). Some countries use these lower cut-offs for overweight and obesity.</p>
""",
    faq_add=[
        ("Is BMI different for women and men?", "No. Adults use the same BMI formula and categories whatever their sex. The difference is in body fat at a given BMI, which BMI alone can't show."),
        ("What BMI is overweight for a child?", "For children and teens, overweight means a BMI at or above the 85th percentile and below the 95th for their age and sex, using CDC growth charts."),
    ],
)

UP["grade-calculator"] = dict(
    meta="Find the score you need on your final exam to reach your target grade. Works out your current grade from weighted categories (homework, tests) too.",
    ui_add="""<div class="wgt" style="margin-top:18px"><h3 style="margin:0 0 6px">Don't know your current grade? Work it out from categories</h3>
<p style="margin:0 0 8px;font-size:.92em">Enter each category's weight and your average score in it. Leave the final exam out.</p>
<style>#wgt{width:100%;table-layout:fixed}#wgt th:first-child{width:44%}#wgt td{padding:4px}#wgt input{width:100%;box-sizing:border-box;min-width:0;padding:8px 10px;font:inherit;border:1px solid var(--line,#ddd);border-radius:8px;background:var(--surface-2,#f4f4ef);color:inherit}#wgt th{font-size:.85em}</style>
<table class="tbl" id="wgt"><thead><tr><th>Category</th><th>Weight (%)</th><th>Your score (%)</th></tr></thead><tbody>
<tr><td><input value="Homework" aria-label="Category 1"></td><td><input type="number" value="20" step="any" aria-label="Weight 1"></td><td><input type="number" value="92" step="any" aria-label="Score 1"></td></tr>
<tr><td><input value="Quizzes" aria-label="Category 2"></td><td><input type="number" value="15" step="any" aria-label="Weight 2"></td><td><input type="number" value="85" step="any" aria-label="Score 2"></td></tr>
<tr><td><input value="Midterm" aria-label="Category 3"></td><td><input type="number" value="25" step="any" aria-label="Weight 3"></td><td><input type="number" value="78" step="any" aria-label="Score 3"></td></tr>
<tr><td><input value="Projects" aria-label="Category 4"></td><td><input type="number" value="15" step="any" aria-label="Weight 4"></td><td><input type="number" value="88" step="any" aria-label="Score 4"></td></tr>
<tr><td><input value="" placeholder="Category" aria-label="Category 5"></td><td><input type="number" value="" step="any" aria-label="Weight 5"></td><td><input type="number" value="" step="any" aria-label="Score 5"></td></tr>
</tbody></table>
<div class="result" id="wout" aria-live="polite"></div>
<button class="btn" id="wuse" type="button">Use as current grade</button></div>""",
    js_add="""
function wcalc(){var sw=0,sx=0;document.querySelectorAll('#wgt tbody tr').forEach(function(r){var i=r.querySelectorAll('input'),w=parseFloat(i[1].value),s=parseFloat(i[2].value);if(w>0&&!isNaN(s)){sw+=w;sx+=w*s}});
 var o=TBX.$('wout');if(!sw){o.innerHTML='Enter at least one weight and score.';TBX.$('wuse').disabled=true;return null}
 var g=sx/sw;TBX.$('wuse').disabled=false;o.innerHTML='<div>Current grade from these categories</div><div class="big">'+g.toFixed(1)+'%</div><div>Weights entered: '+(+sw.toFixed(2))+'%'+(sw<100?' · the remaining '+(+(100-sw).toFixed(2))+'% is usually the final exam':'')+'</div>';return g}
TBX.$('wgt').addEventListener('input',wcalc);
TBX.$('wuse').addEventListener('click',function(){var g=wcalc();if(g==null)return;TBX.$('cur').value=g.toFixed(2);var sw=0;document.querySelectorAll('#wgt tbody tr').forEach(function(r){var i=r.querySelectorAll('input'),w=parseFloat(i[1].value);if(w>0&&!isNaN(parseFloat(i[2].value)))sw+=w});if(sw<100)TBX.$('w').value=+(100-sw).toFixed(2);calc();TBX.$('cur').scrollIntoView({behavior:'smooth',block:'center'})});
wcalc();
""",
    content_add="""
<h2>Weighted grade calculator: your current grade from categories</h2>
<p>Most syllabi weight categories differently, for example homework 20%, quizzes 15%, midterm 25%, projects 15% and the final exam 25%. Your current grade is the weighted average of the categories you have finished:</p>
<span class="formula">Current grade = Σ(weight × score) ÷ Σ(weights so far)</span>
<p><b>Example:</b> homework 92%, quizzes 85%, midterm 78% and projects 88%, with the weights above, give (20×92 + 15×85 + 25×78 + 15×88) ÷ 75 = 6,385 ÷ 75 = <b>85.1%</b>. Click <b>Use as current grade</b> and the final's weight is set to the remaining 25%. To finish with 90% you would need 104.6% on the final; for 85% you need 84.6%.</p>
<h2>Points-based classes</h2>
<p>If your class counts points, divide the points you have earned by the points possible so far. <b>Example:</b> 412 of 480 points is 85.8%. If the final is worth 120 of the course's 600 points, its weight is 20%. An 85% overall needs 510 points, so you need 98 of 120 on the final (81.7%); a 90% overall needs 540 points, which is 128 of 120 and not reachable.</p>
<p>For other weighted averages, such as a GPA or a weighted mean of any numbers, use the <a href="/gpa-calculator/">GPA calculator</a> or the <a href="/weighted-average-calculator/">weighted average calculator</a>.</p>
""",
    faq_add=[
        ("How do I calculate my weighted grade?", "Multiply each category's score by its weight, add the results and divide by the total weight of the categories you have finished. The category table on this page does this for you."),
        ("Can I use this in high school and college?", "Yes. The maths is the same: you only need your current grade (or category scores), the grade you want and the final's weight from your syllabus."),
    ],
)

UP["time-card-calculator"] = dict(
    title="Time Card Calculator with Lunch Breaks — Hours & Pay",
    content_add="""
<h2>Lunch breaks and several clock-ins in one day</h2>
<p>If you clock out for lunch or leave and come back, enter your <b>first clock-in</b> as the start, your <b>last clock-out</b> as the end, and the total unpaid time off the clock in <b>Break</b>.</p>
<p><b>Example:</b> 8:00 AM to 12:00 PM, then 12:45 PM to 5:15 PM. Enter start 08:00, end 17:15 and a 45-minute break. The day is 9 hours 15 minutes minus 45 minutes = <b>8 hours 30 minutes</b>, or 8.5 hours in decimal.</p>
<h2>Two-week pay periods</h2>
<p>Federal overtime in the US is counted per workweek, not per pay period. For a biweekly timesheet, total each week on its own (with overtime after 40 hours), then add the two weeks' pay together. Working 45 hours in week one and 35 in week two gives 5 overtime hours, even though the two-week total is exactly 80.</p>
<h2>Hours and minutes or decimal hours?</h2>
<p>The calculator shows both. 7 hours 45 minutes is 7.75 decimal hours. Use decimal hours when you multiply by an hourly rate; for example, 7.75 × $18 = $139.50.</p>
""",
    faq_add=[
        ("How do I calculate hours worked with a lunch break?", "Enter your start and end time, and put the unpaid lunch in Break in minutes. For 9:00 AM to 5:30 PM with a 30-minute lunch, you get 8 hours."),
        ("How do I calculate a two-week timesheet?", "Total each week separately, because US overtime is based on the 40-hour workweek, then add the two weeks' hours and pay."),
    ],
)

UP["date-difference-calculator"] = dict(
    content_add="""
<h2>Days between dates in Excel and Google Sheets</h2>
<p>With the start date in A2 and the end date in B2:</p>
<ul>
<li>Calendar days: <code>=B2-A2</code> (format the cell as a number). Add 1 to count both the start and end day.</li>
<li>Business days (Monday to Friday): <code>=NETWORKDAYS(A2, B2)</code>. It counts both the start and end dates, and you can pass a range of holiday dates as a third argument.</li>
<li>Whole months or years: <code>=DATEDIF(A2, B2, "M")</code> or <code>=DATEDIF(A2, B2, "Y")</code>.</li>
</ul>
<h2>How many days until a date?</h2>
<p>Leave the start date as today and set the end date to the event, such as a birthday, holiday or exam. The result is the number of days left. For holidays in your country, see our <a href="/holidays/">public holidays by country</a> pages.</p>
""",
    faq_add=[
        ("How do I count days between dates in Excel?", "Subtract the dates: =B2-A2 gives calendar days. For working days use =NETWORKDAYS(A2, B2), which also counts the start and end dates."),
        ("How many days are there until a date?", "Set the start date to today and the end date to the day you're counting to. The calculator shows the days remaining, plus weeks and business days."),
    ],
)


def apply_upgrades(tools):
    for t in tools:
        u = UP.get(t["slug"])
        if not u:
            continue
        for k in ("title", "meta", "h1", "sub"):
            if k in u:
                t[k] = u[k]
        t["ui"] = t["ui"] + u.get("ui_add", "")
        t["js"] = t.get("js", "") + u.get("js_add", "")
        t["content"] = t.get("content", "") + u.get("content_add", "")
        t["faq"] = list(t.get("faq", [])) + list(u.get("faq_add", []))
