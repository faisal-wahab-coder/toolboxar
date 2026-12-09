"""Batch B1: 12 developer tools moved from www.faisalwahab.com to Toolboxar.
Markup lives in tools_moved/<folder>.html; scripts and styles in static/assets/tools/.
Every tool runs in the browser except the link preview checker, which calls /php/og-fetch.php.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = []
CSS = ["/assets/tools/tools.css"]
NOTE = "Last updated 2026-12-09. Originally built by Faisal Wahab for <a href=\"https://www.faisalwahab.com/\">faisalwahab.com</a>."
LIC = '<p>Open-source licences for the libraries used here are in <a href="/assets/tools/vendor/LICENSES.txt">LICENSES.txt</a>.</p>'


def ui(folder):
    with open(os.path.join(HERE, "tools_moved", folder + ".html"), encoding="utf-8") as f:
        return f.read()


def add(folder, scripts, **t):
    t.setdefault("css", CSS)
    t["libs"] = ["/assets/tools/" + s for s in scripts]
    t["ui"] = ui(folder)
    t["js"] = ""
    t.setdefault("note", NOTE)
    TOOLS.append(t)


# ---------------------------------------------------------------- developer
add("hash-generator", ["common.js", "hash-generator.js"],
    slug="hash-generator", cat="developer", name="Hash Generator (MD5, SHA-256, HMAC)",
    short="Hash text or files with MD5, SHA-1 or SHA-2, or make an HMAC, in hex or Base64.",
    keywords=["md5", "sha1", "sha256", "sha512", "checksum", "hmac", "hash"],
    title="Hash Generator: MD5, SHA-1, SHA-256, SHA-512 & HMAC | Toolboxar",
    meta="Calculate MD5, SHA-1, SHA-256, SHA-384 and SHA-512 hashes and HMACs of text or files, in hex or Base64, entirely in your browser. Compare against a known checksum.",
    h1="Hash Generator", sub="MD5, SHA-1, SHA-256, SHA-384 and SHA-512 of text or files, plus HMAC, all at once.",
    related=["base64-encoder-decoder", "password-generator", "uuid-generator", "url-encoder-decoder", "json-formatter"],
    content="""
<p>Hash any text or file with MD5, SHA-1, SHA-256, SHA-384 and SHA-512 at the same time, or add a secret key to get an HMAC. It's the quick way to check a download against its published checksum or to debug a webhook signature.</p>
<h2>How to use the hash generator</h2>
<ol><li>Type or paste text into the box, or choose <b>Hash a file…</b> to hash a file from your device.</li>
<li>Pick the output format: lower-case hex, upper-case hex or Base64.</li>
<li>To make an HMAC instead of a plain hash, enter the secret key in <b>HMAC key</b>.</li>
<li>To verify a download, paste its published checksum into <b>Compare with a known hash</b>. The tool tells you which algorithm matches, if any.</li></ol>
<h2>Good to know</h2>
<ul><li><b>MD5 and SHA-1 are broken for security.</b> Collisions can be created on purpose, so only use them for non-security checksums. Use SHA-256 or stronger for anything that matters.</li>
<li><b>Don't store passwords as plain hashes.</b> Even SHA-256 is far too fast to resist guessing. Use a password hashing function such as Argon2, scrypt or bcrypt.</li>
<li><b>Text is hashed as UTF-8.</b> A trailing newline or a different line ending changes the hash completely, so tick <b>Trim spaces and line breaks</b> if you copied the text from a terminal.</li>
<li><b>HMAC</b> mixes a secret key into the hash so only someone with the key can produce the same value. Webhook signatures and JWT HS256 tokens use it.</li></ul>
<h2>Is my data private?</h2>
<p>Yes. SHA hashes are calculated with your browser's built-in Web Crypto API and MD5 with the page's own code. Your text, files and keys are never uploaded. Need a strong secret to use as an HMAC key? Use the <a href="/password-generator/">password generator</a>.</p>
""",
    faq=[("Which hash should I use for file checksums?", "SHA-256 is the usual choice today. Use MD5 or SHA-1 only when the publisher only gives those values, and only to catch accidental corruption, not tampering."),
         ("Why doesn't my hash match the one in my terminal?", "Usually because of a trailing newline: <code>echo</code> adds one unless you use <code>echo -n</code>. Tick &ldquo;Trim spaces and line breaks&rdquo; or remove the newline, and check the text encoding is UTF-8."),
         ("Can a hash be reversed?", "No. A hash is one-way. Short or common inputs can still be guessed by trying candidates, which is why passwords need a slow password hashing function."),
         ("Is the HMAC key sent anywhere?", "No. The key and message stay in your browser; the HMAC is calculated locally with Web Crypto.")])

add("css-gradient-generator", ["common.js", "css-gradient-generator.js"],
    slug="css-gradient-generator", cat="developer", name="CSS Gradient Generator",
    short="Design linear, radial or conic gradients visually and copy clean CSS.",
    keywords=["css gradient", "linear-gradient", "radial gradient", "conic gradient", "background gradient"],
    title="CSS Gradient Generator: Linear, Radial & Conic | Toolboxar",
    meta="Build linear, radial and conic CSS gradients with any number of colour stops, preview them live and copy the CSS. Free and runs in your browser.",
    h1="CSS Gradient Generator", sub="Choose the type, direction and colour stops, watch the preview update, then copy the CSS.",
    related=["color-converter", "favicon-generator", "markdown-preview", "lorem-ipsum-generator"],
    content="""
<p>Build a CSS gradient by choosing its type, direction and colour stops. The preview updates as you go, and one click copies the finished CSS for your stylesheet.</p>
<h2>How to use the gradient generator</h2>
<ol><li>Choose <b>Linear</b>, <b>Radial</b> or <b>Conic</b>.</li>
<li>Set the angle (linear and conic) or the shape and centre (radial).</li>
<li>Edit the colour stops: change a colour, drag its position, or press <b>+ Add stop</b>. <b>Random</b> gives you a fresh starting point.</li>
<li>Optionally pick a <b>Blend</b> mode, then press <b>Copy</b> to copy the CSS.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Linear, radial and conic gradients</b> work in every current browser without vendor prefixes, so the generated CSS has none.</li>
<li><b>Stops are positions along the gradient.</b> Two stops at the same position make a hard edge, which is how stripes and progress bars are drawn.</li>
<li><b>Banding:</b> long gradients between similar dark colours can show visible steps, especially on large or low-quality screens. A little more contrast between stops, or a subtle noise texture, helps.</li>
<li><b>Interpolation:</b> <code>in oklch</code> (where supported) blends through brighter in-between colours than the default sRGB, which avoids muddy middles between complementary colours. Older browsers ignore it and show the normal gradient.</li></ul>
<p>To get a colour's exact HEX, RGB, HSL or OKLCH value, or to check text contrast on top of your gradient, use the <a href="/color-converter/">colour converter</a>. Everything runs in your browser.</p>
""",
    faq=[("Do I need -webkit- prefixes for gradients?", "No. Linear, radial and conic gradients are supported unprefixed in all current browsers."),
         ("How do I make hard stripes?", "Put two colour stops at the same position, for example <code>red 50%, blue 50%</code>. The colour then changes instantly instead of blending."),
         ("What does &ldquo;in oklch&rdquo; do?", "It blends the colours in the OKLCH colour space, which keeps the middle of the gradient brighter and more even. Browsers that don't support it fall back to the standard sRGB blend.")])

add("url-encoder", ["common.js", "url-encoder.js"],
    slug="url-encoder-decoder", cat="developer", name="URL Encoder & Decoder",
    short="Percent-encode or decode text, and split a URL into its parts and query parameters.",
    keywords=["url encode", "url decode", "percent encoding", "encodeURIComponent", "query string parser"],
    title="URL Encoder, Decoder & Parser (Percent-Encoding) | Toolboxar",
    meta="Percent-encode and decode URLs and query strings, and break a URL into its parts and query parameters. Supports UTF-8, form-style + spaces and whole-URL encoding.",
    h1="URL Encoder & Decoder", sub="Percent-encode text, decode an encoded URL, or split a URL into its parts and parameters.",
    related=["base64-encoder-decoder", "json-formatter", "hash-generator", "link-preview-checker", "qr-code-generator"],
    content="""
<p>Percent-encode text so it's safe to put in a URL, decode an encoded URL back to readable text, or paste a full URL to see its parts and every query parameter decoded.</p>
<h2>How to use it</h2>
<ol><li>Choose <b>Encode</b> or <b>Decode</b> and type or paste into the box. The result updates as you type; <b>Copy</b> copies it.</li>
<li>When encoding, pick <b>Component</b> for a single query value or path segment, or <b>Whole URL</b> to keep the URL's structure working.</li>
<li>Paste a complete address into the <b>URL parser</b> to see its scheme, host, path, fragment and each query parameter, decoded.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Component vs whole URL.</b> Component encoding (<code>encodeURIComponent</code>) also escapes <code>/ ? &amp; = #</code>, which is right for a single query value or path segment. Whole-URL encoding (<code>encodeURI</code>) leaves them alone so the URL still works.</li>
<li><b>Spaces</b> become <code>%20</code> in paths. In HTML form data (<code>application/x-www-form-urlencoded</code>) they become <code>+</code>; tick <b>Spaces as + (form encoding)</b> when you build or read form-style query strings.</li>
<li><b>Encode each value once.</b> Encoding an already-encoded value turns <code>%20</code> into <code>%2520</code>, a common cause of broken links.</li>
<li>Characters outside ASCII, such as Arabic or emoji, are encoded as UTF-8 bytes, as RFC 3986 recommends.</li></ul>
<p>Everything runs in your browser; nothing you paste is sent anywhere. For binary data in text form, use the <a href="/base64-encoder-decoder/">Base64 encoder</a> instead.</p>
""",
    faq=[("What's the difference between encodeURI and encodeURIComponent?", "<code>encodeURIComponent</code> escapes every reserved character, including <code>/ ? &amp; = #</code>, so use it for a single value. <code>encodeURI</code> leaves those characters alone so a complete URL keeps working."),
         ("Why do I see %2520 in my link?", "The value was encoded twice: the <code>%</code> of <code>%20</code> was itself encoded as <code>%25</code>. Decode it once and encode it only once."),
         ("Should spaces be + or %20?", "<code>%20</code> works everywhere in a URL. <code>+</code> means a space only in form-encoded query strings.")])

add("og-preview", ["common.js", "og-preview.js"],
    slug="link-preview-checker", cat="developer", name="Link Preview & Open Graph Checker",
    short="See a page's share preview on LinkedIn, Facebook, X, WhatsApp and Google, and check its Open Graph and meta tags.",
    keywords=["open graph checker", "og image preview", "link preview", "twitter card validator", "meta tags checker", "linkedin preview", "whatsapp preview"],
    title="Link Preview & Open Graph Checker (LinkedIn, Facebook, X, WhatsApp) | Toolboxar",
    meta="Preview how a page looks when shared on LinkedIn, Facebook, X and WhatsApp and listed on Google. Checks og:title, og:image size, twitter:card, meta description and more.",
    h1="Link Preview & Open Graph Checker", sub="See how a link will look when shared, and check its Open Graph, X card and meta tags.",
    related=["favicon-generator", "url-encoder-decoder", "qr-code-generator", "css-gradient-generator"],
    private=False,
    content="""
<p>See how a page will look when it's shared on LinkedIn, Facebook, X and WhatsApp, and how it may appear on Google, then check its Open Graph, X card and meta tags. Enter the page's address, or paste its HTML if the page isn't public yet.</p>
<h2>How to use the link preview checker</h2>
<ol><li>Type the page's address and press <b>Preview</b>.</li>
<li>Read the previews for each service and the list of checks underneath. Each problem says what to change.</li>
<li>For a page that isn't online yet, paste its HTML into the box and press <b>Preview pasted HTML</b>. Pasted HTML never leaves your browser.</li></ol>
<h2>What it checks</h2>
<ul><li><b>The four Open Graph properties</b> the <a href="https://ogp.me/" rel="nofollow noopener">Open Graph protocol</a> lists as required: <code>og:title</code>, <code>og:type</code>, <code>og:image</code> and <code>og:url</code>, plus <code>og:description</code>.</li>
<li><b>The share image</b>: that it loads, and its size and shape against <a href="https://developers.facebook.com/docs/sharing/webmasters/images/" rel="nofollow noopener">Meta's guidance</a> (at least 1200 × 630, close to 1.91:1, under 8 MB) and <a href="https://developer.x.com/en/docs/x-for-websites/cards/overview/summary-card-with-large-image" rel="nofollow noopener">X's large card</a> (2:1, under 5 MB, no SVG). It also checks whether <code>og:image:width</code>, <code>og:image:height</code> and <code>og:image:alt</code> are set.</li>
<li><b>The <code>twitter:card</code> type</b>, which decides between X's small and large previews.</li>
<li><b>Title and description lengths</b> for Google, robots <code>noindex</code> in the page or its headers, redirects on the way, and whether the page has JSON-LD structured data.</li></ul>
<h2>After you fix the tags</h2>
<p>Social networks cache link previews, often for days. To make them read the page again:</p>
<ul><li><b>LinkedIn</b>: paste the link into the <a href="https://www.linkedin.com/post-inspector/" rel="nofollow noopener">Post Inspector</a>.</li>
<li><b>Facebook</b>: use <b>Scrape Again</b> in the <a href="https://developers.facebook.com/tools/debug/" rel="nofollow noopener">Sharing Debugger</a>.</li>
<li><b>X and WhatsApp</b> have no public refresh tool. Adding a harmless query string such as <code>?v=2</code> to the shared link makes them fetch it as a new page.</li></ul>
<h2>How the page is fetched</h2>
<p>Browsers can't read other websites' pages directly, so for this one tool Toolboxar's server fetches the page's HTML and the share image's size for you. It only fetches public addresses over http or https, follows at most five redirects, stops after a few seconds and a size limit, and keeps an anonymised request count for five minutes to prevent abuse. Addresses and results aren't logged. The previews are drawn in your browser from the tags it finds and are approximations: each service draws its own and changes the design from time to time.</p>
<p>Need an icon for the Google result? Make one with the <a href="/favicon-generator/">favicon generator</a>.</p>
""",
    faq=[("What size should my og:image be?", "1200 × 630 pixels (about 1.91:1) works well for Facebook, LinkedIn and WhatsApp. X's large card crops to 2:1, so keep important content away from the top and bottom edges. Keep the file under 5 MB and use JPG or PNG, not SVG."),
         ("I fixed my tags but LinkedIn still shows the old preview. Why?", "LinkedIn caches previews. Paste the link into LinkedIn's Post Inspector to make it fetch the page again. For Facebook, use Scrape Again in the Sharing Debugger."),
         ("Can it check a page on localhost or a staging site behind a login?", "No. The server only fetches public addresses. Paste the page's HTML into the box instead; it's checked in your browser and nothing is sent."),
         ("Does Toolboxar keep the addresses I check?", "No. The address is fetched and the result sent back to your browser. Only an anonymised request count is kept for five minutes to prevent abuse.")])

# ---------------------------------------------------------------- converters
add("color-converter", ["common.js", "color-converter.js"],
    slug="color-converter", cat="converters", name="Color Converter (HEX, RGB, HSL, OKLCH)",
    short="Convert any CSS colour between HEX, RGB, HSL, HSV and OKLCH, and check its contrast.",
    keywords=["hex to rgb", "rgb to hex", "hsl", "oklch", "color converter", "contrast checker", "wcag"],
    title="Color Converter: HEX, RGB, HSL, HSV, OKLCH + Contrast Checker | Toolboxar",
    meta="Convert colours between HEX, RGB, HSL, HSV, HWB, CMYK and OKLCH, and check WCAG contrast against white, black or any colour. Free and runs in your browser.",
    h1="Color Converter", sub="Paste a colour in any CSS format and get it in every other, with its WCAG contrast.",
    related=["css-gradient-generator", "favicon-generator", "unit-converter", "image-converter"],
    content="""
<p>Paste a colour in any CSS format, or pick one, and get it in all the others, together with its contrast against white, black and a colour of your choice.</p>
<h2>How to use the colour converter</h2>
<ol><li>Type or paste a colour into <b>Colour</b>, or press <b>Pick</b> to choose one.</li>
<li>Copy the format you need from the results: HEX, RGB, HSL, HSV, HWB, CMYK or OKLCH.</li>
<li>Check the <b>Contrast</b> ratios. Enter a second colour in <b>Compare with</b> to test a specific text and background pair.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Any CSS colour works as input</b>: <code>#0af</code>, <code>#d90000cc</code>, <code>rgb(217 0 0)</code>, <code>hsl(0 100% 43%)</code>, <code>oklch(55% 0.22 29)</code> or a name like <code>tomato</code>. Your browser parses it, so the result matches what CSS will show.</li>
<li><b>OKLCH</b> is the most useful format for building palettes: changing the lightness keeps the hue looking the same, which isn't true of HSL.</li>
<li><b>Contrast</b> uses the WCAG 2 formula. Normal text needs at least 4.5:1 (AA) and large text 3:1; 7:1 meets AAA. For text read from a distance or in bright light, aim higher than the minimum.</li>
<li><b>CMYK</b> is a simple conversion for reference. Real print colours depend on the printer's ink and paper profile.</li></ul>
<p>Everything runs in your browser. To turn your colours into a background, try the <a href="/css-gradient-generator/">CSS gradient generator</a>.</p>
""",
    faq=[("How do I convert HEX to RGB?", "Paste the HEX value, for example <code>#3f6212</code>, and the RGB value appears straight away: <code>rgb(63 98 18)</code>. Each pair of hex digits is one channel from 0 to 255."),
         ("What contrast ratio do I need for accessible text?", "WCAG 2 asks for at least 4.5:1 for normal text and 3:1 for large text (about 24 px, or 19 px bold) to meet AA. 7:1 meets AAA."),
         ("Is the CMYK value exact for printing?", "No. It's a simple mathematical conversion. Printers use colour profiles for their ink and paper, so ask your printer for the profile if colour must match exactly.")])

add("unix-timestamp", ["common.js", "unix-timestamp.js"],
    slug="unix-timestamp-converter", cat="converters", name="Unix Timestamp Converter",
    short="Turn Unix timestamps into readable dates in any time zone, and dates back into timestamps.",
    keywords=["unix timestamp", "epoch converter", "epoch to date", "timestamp to date", "milliseconds to date"],
    title="Unix Timestamp Converter: Epoch to Date and Back | Toolboxar",
    meta="Convert Unix timestamps to dates and back in any time zone. Detects seconds, milliseconds, microseconds and nanoseconds. Shows the current epoch time live.",
    h1="Unix Timestamp Converter", sub="Epoch time to a readable date in any time zone, and back. The unit is detected automatically.",
    related=["date-difference-calculator", "age-calculator", "time-card-calculator", "hash-generator", "uuid-generator"],
    content="""
<p>Convert a Unix timestamp to a readable date in any time zone, or a date back to a timestamp. Paste seconds, milliseconds, microseconds or nanoseconds; the unit is detected from the number of digits.</p>
<h2>How to use it</h2>
<ol><li>The current timestamp ticks at the top. Use <b>Copy seconds</b> or <b>Copy milliseconds</b> to grab it, or <b>Pause</b> to freeze it.</li>
<li>Choose a <b>Time zone</b> for the results.</li>
<li>Under <b>Timestamp to date</b>, paste a timestamp. Leave <b>Unit</b> on Detect or set it yourself.</li>
<li>Under <b>Date to timestamp</b>, pick a date and time (or press <b>Now</b>) to get its timestamp.</li></ol>
<h2>Good to know</h2>
<ul><li><b>A Unix timestamp counts the seconds since 1 January 1970, 00:00 UTC</b>, ignoring leap seconds. It's the same everywhere in the world; only how it's displayed depends on the time zone.</li>
<li><b>JavaScript and Java use milliseconds</b> (<code>Date.now()</code>, <code>System.currentTimeMillis()</code>), while most Unix tools and many APIs use seconds. A date in 1970 or the year 50,000 usually means the wrong unit.</li>
<li><b>The year 2038 problem:</b> a signed 32-bit seconds counter overflows at 03:14:07 UTC on 19 January 2038. Store timestamps in 64-bit integers.</li>
<li><b>Time zones</b> come from your browser's IANA time zone database, including daylight saving rules.</li></ul>
<p>Everything runs in your browser. To count the days between two dates, use the <a href="/date-difference-calculator/">date difference calculator</a>.</p>
""",
    faq=[("What is epoch time?", "Epoch time (Unix time) is the number of seconds since 00:00:00 UTC on 1 January 1970. It's how most computers and databases store moments in time."),
         ("How can I tell seconds from milliseconds?", "Today's timestamps in seconds have 10 digits, and in milliseconds 13 digits. The converter detects this for you."),
         ("Does a Unix timestamp depend on my time zone?", "No. The number is the same everywhere. Only the date and time you see when it's displayed changes with the time zone.")])

add("csv-json-sql", ["common.js", "csv-json-sql.js"],
    slug="csv-to-json-converter", cat="converters", name="CSV to JSON & SQL Converter",
    short="Convert CSV and JSON both ways, or into SQL INSERT statements with CREATE TABLE for four databases.",
    keywords=["csv to json", "json to csv", "csv to sql", "sql insert generator", "tsv to json", "csv to markdown table"],
    title="CSV to JSON, JSON to CSV & CSV to SQL INSERT Converter | Toolboxar",
    meta="Convert CSV to JSON, JSON to CSV, and CSV or JSON to SQL INSERT statements with CREATE TABLE for PostgreSQL, MySQL, SQLite and SQL Server. Handles quoted fields and Excel exports.",
    h1="CSV, JSON & SQL INSERT Converter", sub="Convert CSV and JSON both ways, or into SQL INSERT statements, privately in your browser.",
    related=["json-formatter", "diff-checker", "word-counter", "case-converter", "unit-converter"],
    content="""
<p>Convert between CSV, TSV and JSON, or turn a spreadsheet export into SQL <code>INSERT</code> statements with a matching <code>CREATE TABLE</code> for PostgreSQL, MySQL, SQLite or SQL Server. It also outputs JSON Lines and Markdown tables. Everything runs in your browser, so you can safely convert exports that contain real data.</p>
<h2>How to use the converter</h2>
<ol><li>Paste your data into <b>Input</b>, use <b>Open file</b>, or try the <b>Sample</b>. The format and CSV delimiter are detected automatically.</li>
<li>Choose the <b>Output</b>: JSON (objects or arrays), JSON Lines, SQL INSERT, CSV or a Markdown table.</li>
<li>For SQL, set the <b>Table name</b>, <b>SQL dialect</b> and <b>Rows per INSERT</b> under Options.</li>
<li><b>Copy</b> the result or <b>Download</b> it as a file.</li></ol>
<h2>What it handles</h2>
<ul><li><b>Real-world CSV</b>: quoted fields with commas, doubled quotes (<code>""</code>) and line breaks inside them, as in RFC 4180 and Excel exports; a byte-order mark at the start; and comma, semicolon (common in European Excel), tab or pipe delimiters.</li>
<li><b>JSON</b>: an array of objects (keys become columns, in the order they first appear), an array of arrays, or an object with a <code>data</code> array. Nested objects are written as JSON text in the cell.</li>
<li><b>Types</b>: numbers, <code>true</code>/<code>false</code> and empty cells become numbers, booleans and <code>null</code> in JSON and SQL. Untick the types option to keep everything as text, for example for phone numbers and IDs with leading zeros (<code>0501234567</code>).</li></ul>
<h2>SQL output</h2>
<ul><li>Column names are quoted the way each database expects: <code>"name"</code> for PostgreSQL and SQLite, <code>`name`</code> for MySQL and <code>[name]</code> for SQL Server, so names with spaces or reserved words still work.</li>
<li>Text is escaped (<code>'</code> becomes <code>''</code>, and backslashes are doubled for MySQL) and written as <code>N'…'</code> for SQL Server, so Arabic and other non-Latin text is stored correctly.</li>
<li><code>CREATE TABLE</code> types are worked out from the values: <code>INTEGER</code>, <code>BIGINT</code>, floating point, <code>BOOLEAN</code> (or <code>BIT</code>/<code>INTEGER</code> where there's no boolean type) and text. Check them before you run the script, and add keys and constraints yourself.</li>
<li>Rows are grouped into multi-row <code>INSERT</code> statements, 100 per statement by default. SQL Server allows at most 1,000 rows in one <code>VALUES</code> list.</li></ul>
<p>To tidy the generated SQL, use the <a href="/sql-formatter/">SQL formatter</a>. To tidy or validate JSON, use the <a href="/json-formatter/">JSON formatter</a>.</p>
""",
    faq=[("How do I convert CSV to JSON?", "Paste the CSV (or open the file), choose JSON (objects) as the output and copy or download the result. Each row becomes an object and each header becomes a key."),
         ("My IDs lost their leading zeros. How do I keep them?", "Untick &ldquo;Turn numbers, true/false and empty cells into numbers, booleans and null&rdquo; in the options so every value is kept as text. Then <code>0501234567</code> stays exactly as it is."),
         ("Is my spreadsheet uploaded?", "No. Parsing and conversion run entirely in your browser, so files with customer or company data never leave your device."),
         ("Which databases are supported for SQL output?", "PostgreSQL, MySQL/MariaDB, SQLite and SQL Server, each with its own identifier quoting, text escaping and column types.")])

# ---------------------------------------------------------------- text
add("markdown-preview", ["common.js", "vendor/marked.min.js", "vendor/purify.min.js", "markdown-preview.js"],
    slug="markdown-preview", cat="text", name="Markdown Previewer & to HTML",
    short="Write Markdown and see it rendered live, then copy the clean HTML.",
    keywords=["markdown preview", "markdown editor", "markdown to html", "github flavored markdown", "md viewer"],
    title="Markdown Previewer & Markdown to HTML Converter (GitHub Style) | Toolboxar",
    meta="Write Markdown and see it rendered live, with GitHub-style tables, task lists and code blocks. Copy or download the sanitised HTML. Runs in your browser.",
    h1="Markdown Previewer", sub="Type Markdown on one side and see it rendered on the other, GitHub-style.",
    related=["word-counter", "case-converter", "diff-checker", "lorem-ipsum-generator", "json-formatter"],
    content="""
<p>Write or paste Markdown and see it rendered as you type. It follows GitHub Flavored Markdown, so tables, task lists, strikethrough and fenced code blocks all work. When you're done, copy the HTML or download it as a file.</p>
<h2>How to use the Markdown previewer</h2>
<ol><li>Type or paste Markdown into the editor, or press <b>Sample</b> to see the syntax in action.</li>
<li>Watch the preview update as you type.</li>
<li>Press <b>Copy HTML</b> to copy the sanitised HTML, or <b>Download .html</b> to save it.</li></ol>
<h2>Good to know</h2>
<ul><li><b>The HTML is sanitised</b> with DOMPurify before it's shown or copied, so scripts and event handlers in the Markdown are removed. Do the same before putting user-written Markdown on your own pages.</li>
<li><b>Renderers differ slightly.</b> GitHub, GitLab, npm and static site generators each add their own extensions, such as mentions, alerts or diagrams. Basic syntax renders the same everywhere.</li>
<li><b>Line breaks:</b> a single newline doesn't start a new line in standard Markdown. End the line with two spaces or a backslash, or leave a blank line for a new paragraph. Tick <b>Line breaks</b> to treat every newline as a break, as GitHub comments do.</li></ul>
<p>Everything renders in your browser; your text isn't sent or saved. Count the words of your draft with the <a href="/word-counter/">word counter</a>.</p>
""" + LIC,
    faq=[("Does it support GitHub tables and task lists?", "Yes. It follows GitHub Flavored Markdown, including tables, task lists (<code>- [x]</code>), strikethrough and fenced code blocks."),
         ("Is the copied HTML safe to put on a website?", "It's sanitised with DOMPurify, which removes scripts and event handlers. You should still sanitise on your own server if visitors can submit Markdown."),
         ("Why are my lines joined together?", "In standard Markdown a single newline isn't a line break. Leave a blank line between paragraphs, end the line with two spaces, or tick &ldquo;Line breaks&rdquo;.")])

add("diff-checker", ["common.js", "vendor/diff.min.js", "diff-checker.js"],
    slug="diff-checker", cat="text", name="Diff Checker (Compare Text & JSON)",
    short="Compare two texts or JSON files and see what changed, side by side or unified, with changed words highlighted.",
    keywords=["diff checker", "compare text", "text compare", "json diff", "compare two files", "find differences"],
    title="Diff Checker Online: Compare Text and JSON Side by Side | Toolboxar",
    meta="Compare two texts or JSON files online and see the differences line by line with changed words highlighted. Side-by-side or unified view, .patch download, nothing uploaded.",
    h1="Diff Checker", sub="Compare two versions of text, code or JSON and see exactly what changed.",
    related=["json-formatter", "word-counter", "case-converter", "markdown-preview", "csv-to-json-converter"],
    content="""
<p>Compare two versions of text, code or JSON and see what changed: line by line, with the changed words highlighted. Choose a side-by-side or unified view, and download the changes as a <code>.patch</code> file. Both texts stay in your browser.</p>
<h2>How to use the diff checker</h2>
<ol><li>Paste the original into <b>Original</b> and the new version into <b>Changed</b>, or use <b>Open file</b> on each side. <b>Sample</b> shows an example.</li>
<li>Choose <b>Text</b> or <b>JSON</b> under <b>Compare as</b>, and <b>Side by side</b> or <b>Unified</b> under <b>View</b>.</li>
<li>Read the <b>Differences</b>. Use <b>Download .patch</b> or <b>Copy unified diff</b> to take the changes with you.</li></ol>
<h2>Options</h2>
<ul><li><b>Compare as JSON</b> parses both sides, sorts every object's keys and formats them the same way first, so you only see real changes in values, not differences in key order or spacing. Array order still counts.</li>
<li><b>Ignore whitespace</b> treats lines as the same when they differ only in spaces, tabs or indentation.</li>
<li><b>Line endings</b> (Windows CRLF or Unix LF) and a missing line break at the end of the text aren't shown as changes.</li>
<li><b>Ignore case</b> treats <code>Apple</code> and <code>apple</code> as the same.</li>
<li><b>Unchanged lines</b> more than three lines away from a change are folded; click a fold to show them.</li></ul>
<p>The <b>Download .patch</b> button saves the changes in the unified diff format that <code>git apply</code> and <code>patch</code> read, with three lines of context.</p>
<p>The comparison uses <a href="https://github.com/kpdecker/jsdiff" rel="nofollow noopener">jsdiff</a>, an open-source diff library (BSD licence). Nothing you paste is uploaded or stored. To clean up JSON before comparing, try the <a href="/json-formatter/">JSON formatter</a>.</p>
""" + LIC,
    faq=[("Can I compare two JSON files that have keys in a different order?", "Yes. Choose &ldquo;JSON (keys sorted, formatted)&rdquo;. Both sides are parsed, keys are sorted and formatting is normalised, so only real value changes show up."),
         ("Can I use the result with Git?", "Yes. Download the .patch file and apply it with <code>git apply</code> or <code>patch</code>; it uses the standard unified diff format."),
         ("Is my text uploaded?", "No. Both texts are compared in your browser and nothing is sent or stored.")])

# ---------------------------------------------------------------- generators
add("lorem-ipsum", ["common.js", "lorem-ipsum.js"],
    slug="lorem-ipsum-generator", cat="generators", name="Lorem Ipsum Generator",
    short="Generate placeholder text by paragraphs, sentences or words, as plain text or HTML.",
    keywords=["lorem ipsum", "placeholder text", "dummy text", "filler text", "lipsum"],
    title="Lorem Ipsum Generator: Placeholder Text in Paragraphs, Sentences or Words | Toolboxar",
    meta="Generate lorem ipsum placeholder text by paragraphs, sentences or words, as plain text or HTML, for mockups and layouts. Free and instant.",
    h1="Lorem Ipsum Generator", sub="Placeholder text by paragraphs, sentences or words, as plain text or HTML.",
    related=["word-counter", "markdown-preview", "case-converter", "css-gradient-generator", "uuid-generator"],
    content="""
<p>Generate placeholder text for mockups, layouts and test data. Choose how many paragraphs, sentences or words you need, as plain text or HTML.</p>
<h2>How to use it</h2>
<ol><li>Set the <b>Amount</b> and choose <b>Paragraphs</b>, <b>Sentences</b> or <b>Words</b>.</li>
<li>Keep or untick <b>Start with &ldquo;Lorem ipsum dolor sit amet…&rdquo;</b>, and tick <b>Wrap in &lt;p&gt; tags</b> if you want HTML.</li>
<li>Press <b>Generate</b>, then <b>Copy</b>.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Lorem ipsum is scrambled Latin</b>, based on a passage from Cicero's <i>De finibus bonorum et malorum</i> (45 BC). It looks like real text without being readable, so reviewers focus on the layout rather than the words.</li>
<li><b>Test with real content too.</b> Lorem ipsum words are short and evenly sized. Real headings, long German compound words, Arabic script and long names break layouts in ways placeholder text won't show.</li>
<li>The text is shuffled fresh each time, apart from the classic opening if you keep it.</li></ul>
<p>Generated in your browser. Check how long your text is with the <a href="/word-counter/">word counter</a>.</p>
""",
    faq=[("What does lorem ipsum mean?", "It's scrambled Latin from Cicero's <i>De finibus bonorum et malorum</i>, written in 45 BC. The words are deliberately jumbled so they don't read as meaningful text."),
         ("Can I get lorem ipsum as HTML?", "Yes. Tick &ldquo;Wrap in &lt;p&gt; tags&rdquo; and each paragraph is wrapped in <code>&lt;p&gt;</code> tags, ready to paste into a template."),
         ("Should I design with lorem ipsum only?", "No. Use it for early layouts, then test with real content, including long words and other scripts, before launch.")])

add("qr-code-scanner", ["common.js", "vendor/zxing-reader.js", "qr-code-scanner.js"],
    slug="qr-code-scanner", cat="generators", name="QR Code Scanner (Camera or Image)",
    short="Scan any QR code, Micro QR or barcode with your camera or from an image, and see what it holds before you open it.",
    keywords=["qr scanner", "qr code reader", "scan qr code from image", "barcode scanner", "qr from screenshot", "wifi qr"],
    title="QR Code Scanner Online: Scan with Camera or from an Image, No Upload | Toolboxar",
    meta="Scan QR codes with your camera or from an image, screenshot or photo. Reads QR, Micro QR and rMQR, inverted, mirrored and damaged codes, and barcodes. Nothing is uploaded.",
    h1="QR Code Scanner", sub="Scan a QR code or barcode with your camera or from a screenshot or photo, and see what it holds first.",
    related=["qr-code-generator", "url-encoder-decoder", "image-converter", "heic-to-jpg", "password-generator"],
    content="""
<p>Scan a QR code with your camera or from an image: a screenshot, a photo or a picture someone sent you. It reads standard QR codes (Model 2 and the older Model 1), Micro QR and rectangular Micro QR (rMQR), including codes that are inverted, mirrored, rotated or partly damaged, and several codes in one image. Tick one box and it reads ordinary barcodes too. The image never leaves your device.</p>
<h2>How to scan a QR code</h2>
<ol><li>Press <b>Scan with camera</b> and allow camera access, then point the camera at the code. Use <b>Torch</b> in the dark and <b>Stop camera</b> when you're done.</li>
<li>Or press <b>Scan an image</b> (or drop an image onto the page) to read a code from a screenshot or photo.</li>
<li>Read the result. Links show the site name first, and nothing opens until you click it.</li></ol>
<h2>What it reads</h2>
<div class="scroll"><table class="tbl"><thead><tr><th>Code</th><th>Examples</th></tr></thead><tbody>
<tr><td>QR Code (Model 2)</td><td>Almost every QR code: links, Wi-Fi, payments, tickets, menus</td></tr>
<tr><td>QR Code Model 1</td><td>The original 1994 format, still found on some older labels</td></tr>
<tr><td>Micro QR</td><td>Tiny codes with one corner square, on small parts and labels</td></tr>
<tr><td>rMQR (rectangular Micro QR)</td><td>Long, thin codes for narrow spaces such as cables and test tubes</td></tr>
<tr><td>With <b>Also read barcodes</b></td><td>EAN-13, EAN-8, UPC-A, UPC-E, Code 128, Code 39, Code 93, Codabar, ITF, GS1 DataBar, Data Matrix, PDF417, Aztec, MaxiCode and others</td></tr>
</tbody></table></div>
<p>Codes that are <b>light on dark</b>, <b>mirrored</b> (seen from behind glass), at an angle, or partly covered are read too, as long as enough of the code is left for its error correction to fill in the rest. <b>Linked QR codes</b> (structured append), which split one long message across up to 16 codes, are joined once you've scanned them all.</p>
<h2>What the content means</h2>
<p>The scanner shows what kind of content the code holds and lays it out clearly: a <b>web link</b> with its site name shown first, <b>Wi-Fi</b> network name, security and password, a <b>contact card</b> (vCard or MECARD), a <b>calendar event</b>, <b>email</b>, <b>phone</b> and <b>text message</b> codes, a <b>map location</b>, <b>bank transfer</b> (EPC) and <b>crypto or UPI payment</b> requests, <b>two-factor (2FA) setup</b> codes, and app links. Anything else is shown as plain text, with the raw bytes for binary codes.</p>
<h2>Scanning safely</h2>
<ul><li><b>Read the site name before opening a link.</b> Fake QR stickers on posters, parking meters and restaurant tables can send you to a look-alike payment page. Nothing opens until you click it.</li>
<li><b>Treat 2FA codes like passwords.</b> A code that starts with <code>otpauth://</code> can recreate your sign-in codes on another phone.</li>
<li><b>Check payment details twice.</b> For bank and crypto codes, confirm the payee through another channel; those payments usually can't be reversed.</li></ul>
<h2>Privacy</h2>
<p>Scanning runs in your browser with <a href="https://github.com/zxing-cpp/zxing-cpp" rel="nofollow noopener">zxing-cpp</a>, an open-source barcode library, compiled to WebAssembly (<a href="https://github.com/Sec-ant/zxing-wasm" rel="nofollow noopener">zxing-wasm</a>). Camera frames and images are read on your device and are not uploaded, recorded or stored. The camera only starts when you press <b>Scan with camera</b>, and stops when it finds a code, when you press <b>Stop camera</b> or when you leave the page. The camera needs your permission and a secure (HTTPS) page, which Toolboxar always uses.</p>
<p>To make your own QR code, use the <a href="/qr-code-generator/">QR code generator</a>.</p>
""" + LIC,
    faq=[("How do I scan a QR code from a screenshot?", "Press &ldquo;Scan an image&rdquo; and choose the screenshot, or drop it onto the page. The code is read on your device without uploading the image."),
         ("Why doesn't the camera start?", "Your browser needs permission to use the camera. Allow it when asked, or enable it in the site settings next to the address bar. The camera also needs a secure HTTPS page and isn't available in some in-app browsers."),
         ("Can it read barcodes on products?", "Yes. Tick &ldquo;Also read barcodes&rdquo; to read EAN, UPC, Code 128, Data Matrix, PDF417 and other formats."),
         ("Is it safe to scan a QR code?", "Scanning itself is safe here: nothing opens automatically. The risk is the content. Check the site name before opening a link, never share 2FA setup codes, and confirm payment details another way.")])

# ---------------------------------------------------------------- image
add("favicon-generator", ["common.js", "zip.js", "favicon-generator.js"],
    slug="favicon-generator", cat="image", name="Favicon Generator (ICO, SVG, Apple Touch)",
    short="Turn a logo or a letter into favicon.ico, SVG, Apple touch and maskable icons, a manifest and the HTML to paste.",
    keywords=["favicon generator", "favicon.ico", "apple touch icon", "maskable icon", "web app manifest", "favicon from text", "emoji favicon"],
    title="Favicon Generator: ICO, SVG, Apple Touch Icon & Web App Manifest | Toolboxar",
    meta="Make a complete favicon set from a logo, a letter or an emoji: favicon.ico (16, 32, 48), SVG, Apple touch icon, 192/512 and maskable icons, web app manifest and HTML. Made in your browser.",
    h1="Favicon Generator", sub="A complete favicon set from a logo, a letter or an emoji, with the HTML to paste.",
    related=["image-resizer", "image-converter", "color-converter", "link-preview-checker", "image-compressor"],
    content="""
<p>Make a complete favicon set from a logo, or from a letter or emoji: <code>favicon.ico</code> with 16, 32 and 48 px sizes, an SVG favicon, the Apple touch icon, 192 and 512 px app icons, a maskable icon and a web app manifest, plus the HTML to paste into your page. Everything is made in your browser.</p>
<h2>How to make a favicon</h2>
<ol><li>Choose <b>From an image</b> and add your logo (SVG or a square PNG works best), or <b>From text or emoji</b> and type 1–3 characters or an emoji.</li>
<li>Adjust the colours, shape, weight and padding, and check the <b>Preview</b> at every size.</li>
<li>Add an <b>App name</b> and <b>Theme colour</b> for the web app manifest.</li>
<li>Press <b>Download ZIP</b>, upload the files to your site's root folder, and copy the snippet under <b>Add to your page's &lt;head&gt;</b>.</li></ol>
<h2>What's in the ZIP</h2>
<div class="scroll"><table class="tbl"><thead><tr><th>File</th><th>Size</th><th>Used by</th></tr></thead><tbody>
<tr><td><code>favicon.ico</code></td><td>16, 32 and 48 px in one file</td><td>Browser tabs, bookmarks, Google Search results</td></tr>
<tr><td><code>favicon.svg</code></td><td>Scalable</td><td>Browsers that support SVG favicons (only when you start from an SVG or from text)</td></tr>
<tr><td><code>apple-touch-icon.png</code></td><td>180 × 180, solid background</td><td>iPhone and iPad home screens</td></tr>
<tr><td><code>icon-192.png</code>, <code>icon-512.png</code></td><td>192 and 512 px</td><td>Android home screen and installed web apps (via the manifest)</td></tr>
<tr><td><code>icon-maskable-512.png</code></td><td>512 px, logo inside the safe zone</td><td>Android launchers that crop icons to circles or other shapes</td></tr>
<tr><td><code>site.webmanifest</code></td><td></td><td>Name, icons and colours for installed web apps</td></tr>
</tbody></table></div>
<p>The maskable icon keeps your logo inside the circle that the <a href="https://www.w3.org/TR/appmanifest/" rel="nofollow noopener">Web App Manifest specification</a> guarantees is always visible: centred, with a radius of 40% of the icon size. The dashed circle in the preview shows it.</p>
<h2>Getting your favicon into Google</h2>
<p>Google shows a site's favicon next to its search results. Its <a href="https://developers.google.com/search/docs/appearance/favicon-in-search" rel="nofollow noopener">favicon guidelines</a> ask for a square icon of at least 8 × 8 px (larger than 48 × 48 is recommended), linked from the home page with <code>rel="icon"</code>, and that neither the home page nor the icon file is blocked from Google's crawlers. Changes can take a while to show up, because Google recrawls favicons on its own schedule.</p>
<h2>Tips</h2>
<ul><li><b>Simplify for 16 px.</b> Detailed logos turn into a blur at tab size. A single letter, or the logo's symbol without the wordmark, usually reads better; the text mode is made for that.</li>
<li><b>Keep the files at the root</b> (<code>/favicon.ico</code>), because some browsers and tools request that path even without a <code>&lt;link&gt;</code> tag.</li></ul>
<p>Need a different size of your logo? Use the <a href="/image-resizer/">image resizer</a>. For app store icons and TV banners, Faisal Wahab's <a href="https://www.faisalwahab.com/tools/">tools for app and TV developers</a> have a dedicated generator.</p>
""",
    faq=[("What size should a favicon be?", "Include a <code>favicon.ico</code> with 16, 32 and 48 px images, an SVG if you have one, a 180 × 180 Apple touch icon and 192 and 512 px PNGs for Android. This generator makes all of them."),
         ("Where do I put the favicon files?", "In your website's root folder, so <code>favicon.ico</code> is at <code>/favicon.ico</code>. Then paste the generated HTML into the <code>&lt;head&gt;</code> of your pages."),
         ("Why isn't my new favicon showing on Google?", "Google recrawls favicons on its own schedule, which can take days or weeks. Make sure the icon is linked from the home page and not blocked by robots.txt."),
         ("Is my logo uploaded?", "No. The icons and the ZIP file are made in your browser.")])
