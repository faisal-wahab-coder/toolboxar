"""Batch B2: 17 developer tools moved from www.faisalwahab.com to Toolboxar.
Markup lives in tools_moved/<folder>.html (the two reference pages use the rendered table from the portfolio);
scripts, data and vendor libraries are in static/assets/tools/. Everything runs in the browser.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = []
CSS = ["/assets/tools/tools.css"]
NOTE = "Last updated 2026-12-09. Originally built by Faisal Wahab for <a href=\"https://www.faisalwahab.com/\">faisalwahab.com</a>."
LIC = '<p>Open-source licences for the libraries used here are in <a href="/assets/tools/vendor/LICENSES.txt">LICENSES.txt</a>.</p>'


def ui(folder):
    with open(os.path.join(HERE, "tools_moved", folder + ".html"), encoding="utf-8") as f:
        return f.read()


def sources(folder):
    with open(os.path.join(HERE, "tools_moved", folder + ".json"), encoding="utf-8") as f:
        d = json.load(f)
    items = "".join(f'<li><a href="{s["url"]}" rel="nofollow noopener">{s["title"]}</a></li>' for s in d["sources"])
    return f'<h2>Sources</h2><ul>{items}</ul><p>Last checked against these sources on {d["checked"]}.</p>'


def add(folder, scripts, **t):
    t.setdefault("css", CSS)
    t.setdefault("cat", "developer")
    t["libs"] = ["/assets/tools/" + s for s in scripts]
    t["ui"] = ui(folder)
    t["js"] = ""
    t.setdefault("note", NOTE)
    TOOLS.append(t)


# ---------------------------------------------------------------- data formats
add("xml-formatter", ["common.js", "xml-formatter.js"],
    slug="xml-formatter", name="XML Formatter & Validator",
    short="Indent or minify XML and catch well-formedness errors before they reach production.",
    keywords=["xml formatter", "xml beautifier", "xml validator", "pretty print xml", "minify xml"],
    title="XML Formatter, Validator & Minifier Online | Toolboxar",
    meta="Format, minify and check XML in your browser. Shows parser errors with their position and keeps comments, CDATA and processing instructions.",
    h1="XML Formatter & Validator", sub="Indent, minify or check XML with your browser's own strict parser.",
    related=["json-formatter", "html-formatter", "yaml-to-json", "json-schema-validator", "diff-checker"],
    content="""
<p>Paste XML to indent it, minify it or check that it's well-formed. Your browser's own XML parser does the checking, so the errors match what a strict parser would report.</p>
<h2>How to use the XML formatter</h2>
<ol><li>Paste your XML into <b>Input XML</b>, or press <b>Sample</b>.</li>
<li>Choose the <b>Indent</b> (2 spaces, 4 spaces or tabs) and press <b>Format</b>, or press <b>Minify</b>.</li>
<li>If the XML isn't well-formed, the error and its position are shown. Otherwise <b>Copy</b> or <b>Download</b> the result.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Well-formed isn't the same as valid.</b> The tool checks XML syntax: matching tags, quoted attributes and a single root element. It doesn't check against a schema (XSD or DTD).</li>
<li><b>Whitespace can matter.</b> In mixed content such as <code>&lt;p&gt;Hello &lt;b&gt;world&lt;/b&gt;&lt;/p&gt;</code>, adding indentation adds spaces to the text, so the formatter keeps text-only elements on one line.</li>
<li><b>Minify</b> removes whitespace between tags and, if you choose, comments. CDATA sections and processing instructions are kept.</li></ul>
<p>Everything runs in your browser; your XML isn't sent anywhere. Working with JSON instead? Use the <a href="/json-formatter/">JSON formatter</a>.</p>
""",
    faq=[("Does this validate XML against an XSD schema?", "No. It checks that the XML is well-formed (correct syntax). Schema validation needs the XSD or DTD and a validating parser."),
         ("Why did formatting add spaces to my text?", "In mixed content, indentation becomes part of the text. The formatter keeps text-only elements on one line, but check elements that mix text and tags."),
         ("Are comments and CDATA kept?", "Yes. Formatting keeps comments, CDATA sections and processing instructions. Minify keeps CDATA and processing instructions, and removes comments only if you choose.")])

add("yaml-to-json", ["common.js", "vendor/js-yaml.min.js", "yaml-to-json.js"],
    slug="yaml-to-json", name="YAML to JSON Converter",
    short="Convert YAML to JSON and back, for config files, CI pipelines and Kubernetes manifests.",
    keywords=["yaml to json", "json to yaml", "yaml converter", "kubernetes yaml", "yaml validator"],
    title="YAML to JSON Converter (and JSON to YAML) Online | Toolboxar",
    meta="Convert YAML to JSON and JSON to YAML in your browser, with clear error messages and line numbers for invalid input. Handles multi-document YAML.",
    h1="YAML to JSON Converter", sub="Convert YAML to JSON or JSON to YAML, with line numbers for any errors.",
    related=["json-formatter", "xml-formatter", "json-schema-validator", "json-to-typescript", "csv-to-json-converter"],
    content="""
<p>Convert YAML to JSON, or JSON to YAML, for config files, CI pipelines and Kubernetes manifests. If the input is invalid, you get an error with its line number.</p>
<h2>How to use it</h2>
<ol><li>Choose <b>YAML → JSON</b> or <b>JSON → YAML</b>.</li>
<li>Paste your input, or press <b>Sample</b>. The result updates as you type.</li>
<li>Pick the <b>Indent</b>, then <b>Copy</b> the result, or press <b>Use as input</b> to convert it back the other way.</li></ol>
<h2>Good to know</h2>
<ul><li><b>YAML is a superset of JSON</b>, so any valid JSON is also valid YAML. The reverse isn't true: anchors, comments and multi-line strings have no JSON equivalent.</li>
<li><b>Comments are lost</b> when converting YAML to JSON, because JSON has no comments.</li>
<li><b>Watch unquoted values.</b> Depending on which YAML version a parser follows, <code>no</code>, <code>on</code> or <code>010</code> can turn into a boolean or a number. This tool uses the YAML 1.2 core schema (js-yaml), where only <code>true</code> and <code>false</code> are booleans. Quote values you want kept as text.</li>
<li><b>Several documents</b> separated by <code>---</code> are converted to a JSON array.</li></ul>
<p>Everything runs in your browser; nothing you paste is sent anywhere. To check the JSON's structure, use the <a href="/json-schema-validator/">JSON Schema validator</a>.</p>
""" + LIC,
    faq=[("Will my YAML comments survive the conversion?", "No. JSON has no comments, so they're dropped when converting YAML to JSON."),
         ("Why did &ldquo;no&rdquo; become false in another tool?", "YAML 1.1 parsers treat words such as no, yes, on and off as booleans. This converter follows YAML 1.2, where only true and false are booleans. Quote values to be safe everywhere."),
         ("Can it convert a file with several YAML documents?", "Yes. Documents separated by <code>---</code> become a JSON array, one item per document.")])

add("json-to-typescript", ["common.js", "json-to-typescript.js"],
    slug="json-to-typescript", name="JSON to TypeScript Converter",
    short="Paste sample JSON and get TypeScript interfaces, with optional and nullable fields worked out.",
    keywords=["json to typescript", "json to ts", "typescript interface generator", "json to type", "api response types"],
    title="JSON to TypeScript Interface & Type Generator | Toolboxar",
    meta="Generate TypeScript interfaces or types from sample JSON. Merges array items, marks optional and nullable fields, and names nested types. Runs in your browser.",
    h1="JSON to TypeScript Converter", sub="Paste a sample API response and get TypeScript interfaces or types for it.",
    related=["json-formatter", "json-schema-validator", "jsonpath-tester", "yaml-to-json", "api-request-builder"],
    content="""
<p>Paste a sample API response and get TypeScript interfaces for it. Objects in arrays are merged, so a field missing from some items becomes optional and a field that is sometimes <code>null</code> becomes nullable.</p>
<h2>How to use it</h2>
<ol><li>Paste your JSON, or press <b>Sample</b>.</li>
<li>Set the <b>Root name</b> and choose whether to declare an <b>interface</b> or a <b>type</b>.</li>
<li><b>Copy</b> the TypeScript into your project.</li></ol>
<h2>Good to know</h2>
<ul><li><b>A sample is only a sample.</b> The types describe the JSON you pasted. If a field can be missing or <code>null</code> in real responses but isn't in your sample, add <code>?</code> or <code>| null</code> yourself, or paste a larger sample.</li>
<li><b>Empty arrays</b> become <code>unknown[]</code>, because there is nothing to infer the item type from.</li>
<li><b>Names</b> come from the keys: <code>user_profile</code> becomes <code>UserProfile</code>. Array item types are singularised where that's simple (<code>items</code> → <code>Item</code>).</li>
<li>Keys that aren't valid identifiers, such as <code>content-type</code>, are quoted.</li></ul>
<p>Everything runs in your browser; your JSON isn't sent anywhere. Tidy the JSON first with the <a href="/json-formatter/">JSON formatter</a> if it's minified.</p>
""",
    faq=[("Interface or type: which should I choose?", "Both describe the same shape. Interfaces can be extended and merged; type aliases can also express unions. For API responses either works, so follow your project's style."),
         ("Why is a field marked optional?", "Because it's missing from at least one object in an array in your sample. If it's always present in real data, remove the <code>?</code>."),
         ("Is my API response uploaded?", "No. The types are generated in your browser.")])

add("json-schema-validator", ["common.js", "vendor/json-schema.min.js", "json-schema-validator.js"],
    slug="json-schema-validator", name="JSON Schema Validator",
    short="Validate JSON against a schema (drafts 4 to 2020-12), with every error located, and draft a schema from an example.",
    keywords=["json schema validator", "validate json", "json schema draft 2020-12", "json schema generator", "json schema online"],
    title="JSON Schema Validator Online (Draft 2020-12, 2019-09, 7, 4) | Toolboxar",
    meta="Validate JSON against a JSON Schema (drafts 2020-12, 2019-09, 7 and 4) and see each error with its location and rule. Can draft a schema from an example. Runs in your browser.",
    h1="JSON Schema Validator", sub="Validate JSON against a schema and see every error with its location and rule.",
    related=["json-formatter", "jsonpath-tester", "json-to-typescript", "yaml-to-json", "xml-formatter"],
    content="""
<p>Validate JSON against a JSON Schema and see every problem, with its location in the data and the rule it breaks. It supports drafts 4, 7, 2019-09 and 2020-12, taken from the schema's <code>$schema</code> or chosen by hand. It can also draft a starting schema from a JSON example. Everything runs in your browser.</p>
<h2>How to use the validator</h2>
<ol><li>Paste your schema into <b>JSON Schema</b> and your data into <b>JSON to validate</b>, or press <b>Sample</b>.</li>
<li>Leave <b>Schema draft</b> on &ldquo;From $schema&rdquo; or choose a draft.</li>
<li>Read the result: a pass, or a table of errors. No schema yet? Paste an example and press <b>Make a schema from the JSON</b>.</li></ol>
<h2>Reading the errors</h2>
<p>Each row gives the place in your data as a JSON Pointer (<code>/platforms/1</code> is the second item of <code>platforms</code>), the schema keyword that failed (<code>enum</code>, <code>minimum</code>, <code>required</code>, <code>additionalProperties</code>…) with where it sits in the schema, and the message.</p>
<h2>Making a schema from an example</h2>
<p><b>Make a schema from the JSON</b> writes a schema that accepts the example: each value's type, every key as <code>required</code>, and array items shaped like the first item. Treat it as a draft. Tighten it with <code>enum</code>, <code>minimum</code>, <code>pattern</code> and <code>format</code>, loosen <code>required</code> for optional fields, and decide whether to allow extra keys with <code>additionalProperties</code>.</p>
<h2>Notes</h2>
<ul><li><b>Drafts differ.</b> <code>items</code> with an array, <code>dependencies</code>, and <code>$ref</code> with sibling keywords behave differently between draft 7 and 2020-12. If a result surprises you, check which draft the schema is meant for.</li>
<li><b><code>format</code> is checked</b> for the common formats (<code>date</code>, <code>date-time</code>, <code>email</code>, <code>uri</code>, <code>uuid</code>, <code>ipv4</code>, <code>ipv6</code> and others), which the newer drafts treat as annotations unless a validator chooses to enforce them.</li>
<li><b>Remote <code>$ref</code>s aren't fetched.</b> References inside the schema (<code>#/$defs/…</code>) work; paste referenced schemas into <code>$defs</code> if you need them.</li></ul>
<p>The validator is <a href="https://github.com/cfworker/cfworker/tree/main/packages/json-schema" rel="nofollow noopener">@cfworker/json-schema</a> (MIT licence). To format or minify the JSON first, use the <a href="/json-formatter/">JSON formatter</a>; to query it, the <a href="/jsonpath-tester/">JSONPath tester</a>.</p>
""" + LIC,
    faq=[("Which JSON Schema draft should I use?", "Use 2020-12 for new schemas unless a tool you depend on (for example an older OpenAPI version) needs draft 7 or 4. Put it in <code>$schema</code> so validators pick it up."),
         ("Can it fetch a $ref from another URL?", "No. Only references inside the pasted schema work. Copy referenced schemas into <code>$defs</code> and point to them with <code>#/$defs/...</code>."),
         ("Is my JSON sent to a server?", "No. Validation runs in your browser.")])

add("jsonpath-tester", ["common.js", "vendor/jsonpath.min.js", "jsonpath-tester.js"],
    slug="jsonpath-tester", name="JSONPath Tester",
    short="Try JSONPath expressions on your JSON and see the matching values, paths or JSON Pointers as you type.",
    keywords=["jsonpath tester", "jsonpath online", "jsonpath filter", "json query", "jsonpath evaluator"],
    title="JSONPath Tester & Evaluator Online (Filters, Recursive Descent) | Toolboxar",
    meta="Test JSONPath expressions online and see matching values, paths or JSON Pointers as you type. Filters, recursive descent, slices and unions, with examples. Runs in your browser.",
    h1="JSONPath Tester", sub="Try JSONPath expressions on your JSON and see the matches as you type.",
    related=["json-formatter", "json-schema-validator", "json-to-typescript", "regex-tester", "yaml-to-json"],
    content="""
<p>Test JSONPath expressions against your JSON and see the matching values, their paths or JSON Pointers as you type. It supports filters such as <code>[?(@.price &lt; 10)]</code>, recursive descent (<code>..</code>), slices, unions and key names (<code>~</code>). Runs in your browser.</p>
<h2>How to use it</h2>
<ol><li>Paste your JSON, or press <b>Sample</b>.</li>
<li>Type a <b>JSONPath expression</b>, or click one of the examples, such as &ldquo;every price&rdquo; or &ldquo;books with an ISBN&rdquo;.</li>
<li>Choose <b>Result as</b> values, paths or JSON Pointers, then <b>Copy</b> the result.</li></ol>
<h2>JSONPath in brief</h2>
<div class="scroll"><table class="tbl"><thead><tr><th>Expression</th><th>Means</th></tr></thead><tbody>
<tr><td><code>$</code></td><td>The root of the document</td></tr>
<tr><td><code>.name</code> or <code>['name']</code></td><td>A child by name</td></tr>
<tr><td><code>..name</code></td><td><code>name</code> at any depth</td></tr>
<tr><td><code>*</code></td><td>Every child</td></tr>
<tr><td><code>[0]</code>, <code>[-1:]</code>, <code>[0,2]</code>, <code>[1:3]</code></td><td>An index, the last item, a list, a slice</td></tr>
<tr><td><code>[?(@.price &lt; 10)]</code></td><td>Items where the filter is true (<code>@</code> is the current item)</td></tr>
<tr><td><code>~</code> (after a path)</td><td>The property names instead of the values</td></tr>
</tbody></table></div>
<h2>Where JSONPath behaves differently</h2>
<p>JSONPath was only described informally for years, so tools differ on details such as filter syntax, whether a single result is wrapped in an array, and how <code>..</code> orders results. <a href="https://www.rfc-editor.org/rfc/rfc9535" rel="nofollow noopener">RFC 9535</a> now standardises the core of it. This tester uses <a href="https://github.com/JSONPath-Plus/JSONPath" rel="nofollow noopener">jsonpath-plus</a> (MIT licence), which follows the original syntax and adds extras such as <code>~</code>, always wraps results in an array, and runs filters with its own safe evaluator rather than JavaScript <code>eval</code>. Check that the library your code uses gives the same results for the expressions you rely on.</p>
<p>To validate the structure of the JSON instead, use the <a href="/json-schema-validator/">JSON Schema validator</a>.</p>
""" + LIC,
    faq=[("What does $..price mean?", "Every <code>price</code> property at any depth in the document. <code>$</code> is the root and <code>..</code> searches all levels below it."),
         ("How do I filter array items?", "Use a filter expression, for example <code>$.store.book[?(@.price &lt; 10)]</code>. <code>@</code> is the item being tested."),
         ("Will my code's JSONPath library give the same result?", "Usually, for simple paths. Filters and result wrapping vary between libraries, so test important expressions with the library you use. RFC 9535 standardises the core syntax.")])

add("sql-formatter", ["common.js", "vendor/sql-formatter.min.js", "sql-formatter.js"],
    slug="sql-formatter", name="SQL Formatter",
    short="Tidy long SQL queries with the right dialect, keyword case and indentation.",
    keywords=["sql formatter", "sql beautifier", "format sql online", "mysql formatter", "postgresql formatter", "pretty print sql"],
    title="SQL Formatter & Beautifier for MySQL, PostgreSQL, SQL Server, SQLite | Toolboxar",
    meta="Format SQL in your browser for standard SQL, MySQL, MariaDB, PostgreSQL, SQL Server, SQLite, Oracle PL/SQL and BigQuery, with your choice of keyword case and indentation.",
    h1="SQL Formatter", sub="Turn long or minified SQL into readable queries, with the right dialect and keyword case.",
    related=["csv-to-json-converter", "json-formatter", "xml-formatter", "html-formatter", "diff-checker"],
    content="""
<p>Paste a long or minified SQL query and get it back with one clause per line, consistent keyword case and indentation. Pick your database so its own syntax is recognised.</p>
<h2>How to use the SQL formatter</h2>
<ol><li>Paste your SQL, or press <b>Sample</b>.</li>
<li>Choose the <b>Dialect</b>, the <b>Keywords</b> case and the <b>Indent</b>.</li>
<li>Press <b>Format</b>, then <b>Copy</b> the result or <b>Download .sql</b>.</li></ol>
<h2>Good to know</h2>
<ul><li><b>The dialect matters.</b> Each database has its own quoting and keywords: backticks in MySQL, square brackets in SQL Server, <code>$1</code> parameters and <code>::</code> casts in PostgreSQL. Choose the one you use for the best result.</li>
<li><b>Formatting doesn't validate your query.</b> It arranges the text; it doesn't check table names or run anything. A query with a syntax error may still be formatted, or may come back with an error.</li>
<li><b>Placeholders</b> such as <code>?</code>, <code>:name</code> and <code>$1</code> are kept as they are.</li></ul>
<p>Formatting is done by the open-source sql-formatter library, in your browser. Your SQL isn't sent anywhere. Need INSERT statements from a spreadsheet? Use the <a href="/csv-to-json-converter/">CSV to SQL converter</a>.</p>
""" + LIC,
    faq=[("Does the SQL formatter check my query for errors?", "No. It only rearranges the text. Run the query against your database, or use its EXPLAIN, to check it."),
         ("Which databases are supported?", "Standard SQL, MySQL, MariaDB, PostgreSQL, SQL Server (T-SQL), SQLite, Oracle PL/SQL and BigQuery."),
         ("Is my SQL uploaded?", "No. Formatting runs in your browser, so queries with real table names or data stay on your device.")])

# ---------------------------------------------------------------- API and HTTP
add("http-status-codes", ["common.js"],
    slug="http-status-codes", name="HTTP Status Codes Reference",
    short="Search every registered HTTP status code, what it means and when an API should return it.",
    keywords=["http status codes", "http response codes", "404", "401 vs 403", "rest api status codes", "rfc 9110"],
    title="HTTP Status Codes: Full List & When to Use Each (RFC 9110) | Toolboxar",
    meta="Every registered HTTP status code with its meaning and when to use it, from 100 Continue to 511, based on RFC 9110 and the IANA registry. Search by number or word.",
    h1="HTTP Status Codes", sub="Every registered status code, what it means and when an API should send it.",
    related=["api-request-builder", "curl-to-code", "url-encoder-decoder", "jwt-decoder", "link-preview-checker"],
    content="""
<p>Every HTTP status code in the IANA registry, with what it means and when an API should send it. Search by number or by word, such as &ldquo;conflict&rdquo; or &ldquo;rate limit&rdquo;, or filter by class.</p>
<h2>Choosing the right code</h2>
<ul><li><b>401 or 403?</b> 401 means &ldquo;who are you?&rdquo;: no credentials, or invalid ones. 403 means &ldquo;I know who you are, and the answer is no&rdquo;.</li>
<li><b>400 or 422?</b> Use 400 when the request can't be parsed at all, and 422 when it parses but the values fail validation.</li>
<li><b>301 or 308, 302 or 307?</b> 308 and 307 guarantee the method and body are kept on redirect; 301 and 302 let clients turn a POST into a GET.</li>
<li><b>404 or 410?</b> 410 says the resource was removed on purpose and won't come back.</li>
<li><b>Always send a body with errors</b> that tells the developer what went wrong. RFC 9457 (Problem Details) defines a standard JSON shape for it.</li></ul>
""" + sources("http-status-codes"),
    faq=[("What's the difference between 401 and 403?", "401 Unauthorized means the request has no valid credentials. 403 Forbidden means the server knows who you are but won't allow the action."),
         ("When should an API return 422 instead of 400?", "Return 400 when the request is malformed and can't be parsed, and 422 when it's well-formed but the data fails validation."),
         ("Which redirect keeps a POST as a POST?", "307 (temporary) and 308 (permanent) keep the method and body. 301 and 302 allow clients to change a POST into a GET.")])

add("api-request-builder", ["common.js", "http-codegen.js", "api-request-builder.js"],
    slug="api-request-builder", name="API Request Builder",
    short="Fill in method, URL, headers and body, and copy the request as cURL or code in six languages.",
    keywords=["api request builder", "curl generator", "fetch code generator", "http request builder", "rest client code"],
    title="API Request Builder: Generate cURL, fetch, Python, Dart, Swift & Kotlin | Toolboxar",
    meta="Build an HTTP request with method, headers, query parameters, auth and body, then copy it as cURL, JavaScript fetch, Python, Dart, Swift or Kotlin code.",
    h1="API Request Builder", sub="Fill in a request once and copy it as cURL or code for six languages.",
    related=["curl-to-code", "http-status-codes", "jwt-decoder", "url-encoder-decoder", "json-formatter"],
    content="""
<p>Fill in a request once and copy it in the format you need: a cURL command to run in a terminal, or code for JavaScript, Python, Dart, Swift or Kotlin. It's handy when you're writing API docs, sharing a reproducible example with a backend developer, or wiring an endpoint into an app.</p>
<h2>How to build a request</h2>
<ol><li>Choose the <b>Method</b> and enter the <b>URL</b>.</li>
<li>Add <b>Query parameters</b> and <b>Headers</b> with the <b>+ Add</b> buttons.</li>
<li>Pick the <b>Auth</b> type (Bearer token, Basic or an API key header) and fill it in.</li>
<li>For POST, PUT and PATCH, choose the <b>Body</b> type (JSON, form or raw text) and enter the content.</li>
<li>Choose the language tab and press <b>Copy</b>.</li></ol>
<h2>Good to know</h2>
<ul><li><b>This page builds requests; it doesn't send them.</b> Browsers block most cross-site API calls (CORS), and Toolboxar doesn't pass your requests or tokens through a server. Run the cURL in a terminal, or the code in your app.</li>
<li><b>Query parameters</b> you add are encoded and appended to the URL for you, so values with spaces or <code>&amp;</code> stay intact.</li>
<li><b>Basic auth</b> is turned into an <code>Authorization: Basic</code> header (Base64 of <code>user:password</code>). Base64 isn't encryption, so only send it over HTTPS.</li>
<li>Be careful when sharing generated snippets: they contain whatever tokens you typed.</li></ul>
<p>Everything stays in your browser; nothing you enter is stored or sent. Already have a cURL command? Turn it into code with <a href="/curl-to-code/">cURL to code</a>.</p>
""",
    faq=[("Can I send the request from this page?", "No. The tool generates the request as cURL or code. Browsers block most cross-site API calls, and Toolboxar doesn't route requests or tokens through its server."),
         ("Which languages can it generate?", "cURL, JavaScript (fetch), Python (requests), Dart (http), Swift (URLSession) and Kotlin (OkHttp)."),
         ("Are my tokens stored?", "No. Everything you type stays in your browser and isn't saved. Remove tokens before sharing the generated code.")])

add("curl-to-code", ["common.js", "http-codegen.js", "curl-to-code.js"],
    slug="curl-to-code", name="cURL to Code Converter",
    short="Paste a cURL command from your browser's dev tools and get the same request in your language.",
    keywords=["curl to code", "curl to fetch", "curl to python", "curl to dart", "curl converter", "copy as curl"],
    title="cURL to Code Converter: fetch, Python, Dart, Swift & Kotlin | Toolboxar",
    meta="Convert a cURL command to JavaScript fetch, Python requests, Dart http, Swift URLSession or Kotlin OkHttp. Handles headers, data, auth, cookies and forms. Runs in your browser.",
    h1="cURL to Code Converter", sub="Paste a cURL command and get the same request in JavaScript, Python, Dart, Swift or Kotlin.",
    related=["api-request-builder", "http-status-codes", "json-formatter", "url-encoder-decoder", "jwt-decoder"],
    content="""
<p>Paste a cURL command and get the same request in JavaScript, Python, Dart, Swift or Kotlin. It understands what browsers give you from DevTools → Network → right-click → <b>Copy as cURL</b>, including <code>$'…'</code> quoting.</p>
<h2>How to use it</h2>
<ol><li>Paste your cURL command into <b>cURL command</b>, or press <b>Sample</b>.</li>
<li>Choose the language tab you need.</li>
<li>Press <b>Copy</b> and paste the code into your project.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Supported options:</b> <code>-X</code>, <code>-H</code>, <code>-d</code> and its variants (<code>--data-raw</code>, <code>--data-binary</code>, <code>--data-urlencode</code>), <code>--json</code>, <code>-F</code> forms and file uploads, <code>-u</code> basic auth, <code>-b</code> cookies, <code>-A</code>, <code>-e</code>, <code>-G</code> and <code>-I</code>. Options that only change how cURL behaves, such as <code>-L</code>, <code>-s</code>, <code>-k</code> and <code>--compressed</code>, are listed but don't change the request.</li>
<li><b>Copied requests carry your session.</b> &ldquo;Copy as cURL&rdquo; includes cookies and auth headers. Remove them before sharing the code, and don't commit them to a repository.</li>
<li><b><code>-k</code> (insecure)</b> turns off certificate checks in cURL. The generated code keeps normal checks; turning them off in an app is almost always a mistake.</li></ul>
<p>Everything runs in your browser; your command, cookies and tokens aren't sent anywhere. To build a request from scratch, use the <a href="/api-request-builder/">API request builder</a>.</p>
""",
    faq=[("How do I get a cURL command from my browser?", "Open DevTools, go to the Network tab, right-click the request and choose Copy → Copy as cURL. Paste it here."),
         ("Does it handle file uploads?", "Yes. <code>-F</code> form fields and file uploads are converted to multipart form code in each language."),
         ("Is it safe to paste a command with my cookies?", "The conversion happens in your browser and nothing is sent. Still remove cookies and tokens before sharing the generated code.")])

add("jwt-decoder", ["common.js", "jwt-decoder.js"],
    slug="jwt-decoder", name="JWT Decoder & Verifier",
    short="Read a JWT's header and claims, check expiry, and verify HMAC signatures without sending the token anywhere.",
    keywords=["jwt decoder", "decode jwt", "jwt verify", "json web token", "hs256", "jwt expiry"],
    title="JWT Decoder & HS256 Signature Verifier (Token Never Leaves Your Device) | Toolboxar",
    meta="Decode a JSON Web Token's header and payload locally, read its expiry and issue times in your time zone, and verify HS256, HS384 or HS512 signatures. Tokens never leave your device.",
    h1="JWT Decoder", sub="Read a JSON Web Token's header and claims, and verify HMAC signatures, without sending it anywhere.",
    related=["hash-generator", "base64-encoder-decoder", "api-request-builder", "unix-timestamp-converter", "json-formatter"],
    content="""
<p>Paste a JSON Web Token to read its header and claims. Dates such as <code>exp</code> and <code>iat</code> are shown in your time zone, and you can check an HS256, HS384 or HS512 signature with the shared secret.</p>
<h2>How to decode a JWT</h2>
<ol><li>Paste the token into <b>JSON Web Token</b>, or press <b>Sample</b>.</li>
<li>Read the decoded header and payload, with dates converted and expiry highlighted.</li>
<li>To check an HMAC signature, open <b>Verify an HMAC signature</b>, enter the <b>Secret</b> and press <b>Verify</b>. <b>Clear</b> removes the token when you're done.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Decoding isn't verifying.</b> Anyone can read a JWT's payload; it's only Base64URL-encoded. Your server must verify the signature and check <code>exp</code>, <code>nbf</code>, <code>iss</code> and <code>aud</code> before trusting it.</li>
<li><b>RS256 and ES256 tokens</b> are signed with a private key and verified with the issuer's public key (usually from a JWKS endpoint). This tool decodes them but only verifies HMAC (HS) signatures.</li>
<li><b>Treat tokens like passwords.</b> This page decodes them locally and sends nothing, but a valid access token pasted into an online tool that does upload it can be used by someone else until it expires.</li>
<li><code>alg: none</code> means the token isn't signed. Servers should reject it.</li></ul>
<h2>Your token stays on your device</h2>
<p>Everything runs in your browser: the token and the secret never leave this page, and they aren't logged, stored or put in the address bar. Toolboxar doesn't send them to any server.</p>
""",
    faq=[("Is it safe to paste a production JWT here?", "The token is decoded in your browser and never sent, stored or logged. Even so, treat live tokens like passwords and prefer expired or test tokens when you can."),
         ("Why does it say the signature can't be verified?", "Only HMAC signatures (HS256, HS384, HS512) can be checked here, using the shared secret. RS256 and ES256 tokens need the issuer's public key, which this tool doesn't fetch."),
         ("How do I see when a token expires?", "The <code>exp</code> claim is converted from a Unix timestamp into a date in your time zone, with a note if it has already passed.")])

# ---------------------------------------------------------------- HTML
add("html-entities", ["common.js", "html-entities.js"],
    slug="html-entity-encoder-decoder", name="HTML Entity Encoder & Decoder",
    short="Escape special characters as HTML entities, or turn entities back into plain text.",
    keywords=["html entities", "html escape", "html unescape", "encode html", "decode html entities", "&amp;"],
    title="HTML Entity Encoder & Decoder (Escape / Unescape HTML) | Toolboxar",
    meta="Escape text for safe use in HTML, or decode HTML entities back to text. Choose named, decimal or hex entities and whether to encode non-ASCII characters.",
    h1="HTML Entity Encoder & Decoder", sub="Escape text for HTML, or turn entities like &amp;amp; back into characters.",
    related=["html-formatter", "url-encoder-decoder", "base64-encoder-decoder", "markdown-preview", "xml-formatter"],
    content="""
<p>Escape text so it shows as text inside HTML, or turn HTML entities such as <code>&amp;amp;</code>, <code>&amp;#169;</code> and <code>&amp;eacute;</code> back into the characters they stand for.</p>
<h2>How to use it</h2>
<ol><li>Choose <b>Encode</b> or <b>Decode</b>.</li>
<li>When encoding, choose what to encode (only the five special characters, those plus all non-ASCII, or everything except letters and digits) and the <b>Style</b>: named, decimal or hex.</li>
<li>Type or paste your text, then <b>Copy</b> the result.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Five characters matter most:</b> <code>&amp;</code> <code>&lt;</code> <code>&gt;</code> <code>"</code> and <code>'</code>. Escaping them stops text from being read as markup, which is the core of preventing XSS when you build HTML by hand.</li>
<li><b>Non-ASCII characters don't need escaping</b> in a UTF-8 page. Encode them only when the HTML goes somewhere that can't be trusted to keep UTF-8, such as some email systems.</li>
<li><b>Escaping depends on where the text goes.</b> HTML escaping is right for element content and quoted attributes. Inside <code>&lt;script&gt;</code>, a URL or CSS you need different escaping, so prefer your framework's built-in escaping.</li>
<li>The decoder understands every named entity in the HTML standard, because it uses your browser's own HTML parser.</li></ul>
<p>Everything runs in your browser; nothing is sent anywhere. For URLs, use the <a href="/url-encoder-decoder/">URL encoder</a> instead.</p>
""",
    faq=[("Which characters must be escaped in HTML?", "&amp;, &lt;, &gt;, the double quote and the single quote. Escaping those five is enough for element content and quoted attributes in a UTF-8 page."),
         ("Named or numeric entities: which should I use?", "Both work in browsers. Named entities (&amp;eacute;) are easier to read; numeric ones (&amp;#233;) work everywhere, including in XML."),
         ("Does escaping HTML protect against XSS everywhere?", "Only in HTML content and quoted attributes. JavaScript, URLs and CSS each need their own escaping, so use your framework's built-in escaping where possible.")])

add("html-formatter", ["common.js", "vendor/beautifier.min.js", "html-formatter.js"],
    slug="html-formatter", name="HTML Formatter & Beautifier",
    short="Re-indent messy or minified HTML, including its inline CSS and JavaScript.",
    keywords=["html formatter", "html beautifier", "pretty print html", "format html online", "minify html"],
    title="HTML Formatter & Beautifier (Indent Minified HTML, CSS & JS) | Toolboxar",
    meta="Format messy or minified HTML with proper indentation, including inline CSS and JavaScript, or strip comments and whitespace. Runs in your browser.",
    h1="HTML Formatter", sub="Re-indent messy or minified HTML, including the CSS and JavaScript inside it.",
    related=["xml-formatter", "html-entity-encoder-decoder", "json-formatter", "markdown-preview", "css-gradient-generator"],
    content="""
<p>Paste minified or messy HTML and get it back neatly indented, including any CSS in <code>&lt;style&gt;</code> and JavaScript in <code>&lt;script&gt;</code> tags. You can also strip comments and the whitespace between tags.</p>
<h2>How to use the HTML formatter</h2>
<ol><li>Paste your HTML, or press <b>Sample</b>.</li>
<li>Choose the <b>Indent</b> and how to <b>Wrap attributes</b>.</li>
<li>Press <b>Format</b> (or <b>Minify</b>), then <b>Copy</b> or <b>Download</b> the result.</li></ol>
<h2>Good to know</h2>
<ul><li><b>Formatting can change whitespace-sensitive content.</b> Text in <code>&lt;pre&gt;</code> and <code>&lt;textarea&gt;</code> is left alone, but inline elements may gain or lose spaces between them. Check the result where spacing matters.</li>
<li><b>The minifier here is basic</b>: it removes comments and whitespace between tags. Build tools such as html-minifier-terser do far more and are what you should use in production.</li>
<li><b>Invalid HTML isn't fixed.</b> Unclosed tags are indented as they are, which often makes the mistake easier to spot.</li></ul>
<p>Formatting uses the open-source js-beautify library, in your browser. Your HTML isn't sent anywhere.</p>
""" + LIC,
    faq=[("Does it format the CSS and JavaScript inside the page?", "Yes. Code in <code>&lt;style&gt;</code> and <code>&lt;script&gt;</code> tags is indented too."),
         ("Will it fix broken HTML?", "No. Unclosed or mismatched tags are kept as they are, though the indentation usually makes them easy to spot."),
         ("Should I use the minifier for my live site?", "It's fine for quick jobs. For production, a build tool such as html-minifier-terser removes much more.")])

# ---------------------------------------------------------------- scheduling, regex, git
add("cron-builder", ["common.js", "cron-builder.js"],
    slug="cron-expression-builder", name="Cron Expression Builder",
    short="Build a cron schedule, read it in plain English and check its next run times.",
    keywords=["cron expression", "crontab generator", "cron builder", "cron explainer", "cron schedule", "every 5 minutes cron"],
    title="Cron Expression Builder & Explainer (Next Run Times) | Toolboxar",
    meta="Build or paste a standard five-field cron expression, read it in plain English and see its next run times in your time zone or UTC.",
    h1="Cron Expression Builder", sub="Build or paste a cron expression, read it in plain English and check the next run times.",
    related=["unix-timestamp-converter", "regex-tester", "git-commands", "date-difference-calculator", "time-card-calculator"],
    content="""
<p>Type or build a cron expression and read back what it means in plain English, with the next run times so you can check it does what you expect.</p>
<h2>How to use it</h2>
<ol><li>Type an expression into <b>Cron expression</b>, or start from a preset such as <b>Every 5 minutes</b> or <b>Weekdays 09:30</b>.</li>
<li>Adjust the <b>Minute</b>, <b>Hour</b>, <b>Day of month</b>, <b>Month</b> and <b>Day of week</b> fields.</li>
<li>Check the plain-English description and the next run times, shown in your time zone or UTC, then <b>Copy</b> the expression.</li></ol>
<h2>Cron syntax in one table</h2>
<div class="scroll"><table class="tbl"><thead><tr><th>Field</th><th>Allowed values</th><th>Special characters</th></tr></thead><tbody>
<tr><td>Minute</td><td>0–59</td><td><code>*</code> <code>,</code> <code>-</code> <code>/</code></td></tr>
<tr><td>Hour</td><td>0–23</td><td><code>*</code> <code>,</code> <code>-</code> <code>/</code></td></tr>
<tr><td>Day of month</td><td>1–31</td><td><code>*</code> <code>,</code> <code>-</code> <code>/</code></td></tr>
<tr><td>Month</td><td>1–12 or JAN–DEC</td><td><code>*</code> <code>,</code> <code>-</code> <code>/</code></td></tr>
<tr><td>Day of week</td><td>0–7 or SUN–SAT (0 and 7 are Sunday)</td><td><code>*</code> <code>,</code> <code>-</code> <code>/</code></td></tr>
</tbody></table></div>
<h2>Good to know</h2>
<ul><li><b>Day of month and day of week are combined with OR.</b> If both are restricted, as in <code>0 9 1 * MON</code>, the job runs on the 1st <i>and</i> on every Monday. That surprises a lot of people.</li>
<li><b>Cron uses the server's time zone</b>, often UTC. Check the time zone of the machine, container or CI service that runs the job; GitHub Actions, for example, uses UTC.</li>
<li><b>This is standard five-field cron</b> (Linux crontab, Kubernetes CronJob, GitHub Actions). Quartz and Spring use six or seven fields with seconds and <code>?</code>, <code>L</code>, <code>W</code> and <code>#</code>, which this tool doesn't support.</li>
<li>Jobs scheduled at exactly the hour all start at once on shared systems. A slightly odd minute, such as <code>17 3 * * *</code>, spreads the load.</li></ul>
<p>Everything runs in your browser.</p>
""",
    faq=[("How do I run a cron job every 5 minutes?", "Use <code>*/5 * * * *</code>. The <code>*/5</code> in the minute field means every fifth minute."),
         ("Why does my job run on more days than I expected?", "When both day of month and day of week are set, cron runs the job if either matches. Set one of them to <code>*</code>."),
         ("Does it support Quartz cron with seconds?", "No. It handles standard five-field cron used by crontab, Kubernetes and GitHub Actions.")])

add("regex-tester", ["common.js", "regex-tester.js"],
    slug="regex-tester", name="Regex Tester (JavaScript)",
    short="Test a regular expression live, with highlighted matches, capture groups and replacements.",
    keywords=["regex tester", "regular expression tester", "javascript regex", "regex online", "regex replace"],
    title="Regex Tester Online for JavaScript (Matches, Groups & Replace) | Toolboxar",
    meta="Test JavaScript regular expressions against your own text, with highlighted matches, capture groups and a live replace preview. Runaway patterns are stopped after two seconds.",
    h1="Regex Tester", sub="Test a regular expression live, with highlighted matches, capture groups and replacements.",
    related=["regex-patterns", "jsonpath-tester", "diff-checker", "url-encoder-decoder", "word-counter"],
    content="""
<p>Write a regular expression, paste some test text and see every match highlighted as you type, with capture groups listed and a live replace preview. It uses your browser's JavaScript regex engine.</p>
<h2>How to use the regex tester</h2>
<ol><li>Type your <b>Pattern</b> and choose its <b>Flags</b> (for example <code>g</code>, <code>i</code>, <code>m</code>).</li>
<li>Paste your <b>Test text</b>. Matches are highlighted and capture groups listed as you type.</li>
<li>Optionally enter a <b>Replace with</b> value to preview the result, then <b>Copy</b> it.</li></ol>
<p>Need a ready-made pattern for email, IBAN or phone numbers? Start from the <a href="/regex-patterns/">regex pattern library</a> and open any pattern here.</p>
<h2>Quick reference</h2>
<div class="scroll"><table class="tbl"><thead><tr><th>Pattern</th><th>Matches</th></tr></thead><tbody>
<tr><td><code>.</code></td><td>Any character except a line break (any character with the <code>s</code> flag)</td></tr>
<tr><td><code>\\d</code> <code>\\w</code> <code>\\s</code></td><td>Digit, word character (letter, digit, underscore), whitespace</td></tr>
<tr><td><code>[abc]</code> <code>[^abc]</code> <code>[a-z]</code></td><td>One of, none of, or a range of characters</td></tr>
<tr><td><code>*</code> <code>+</code> <code>?</code> <code>{2,5}</code></td><td>0 or more, 1 or more, 0 or 1, 2 to 5 times. Add <code>?</code> to make them lazy</td></tr>
<tr><td><code>^</code> <code>$</code> <code>\\b</code></td><td>Start, end (of each line with <code>m</code>), word boundary</td></tr>
<tr><td><code>(…)</code> <code>(?&lt;name&gt;…)</code> <code>(?:…)</code></td><td>Capture group, named group, group that doesn't capture</td></tr>
<tr><td><code>a|b</code></td><td>a or b</td></tr>
<tr><td><code>(?=…)</code> <code>(?!…)</code> <code>(?&lt;=…)</code> <code>(?&lt;!…)</code></td><td>Lookahead and lookbehind</td></tr>
</tbody></table></div>
<h2>Good to know</h2>
<ul><li><b>Regex flavours differ.</b> This tester uses JavaScript's engine. Python, Java, .NET and PCRE (PHP) mostly agree but differ in details such as lookbehind rules and named-group syntax. Test in the language you'll run it in.</li>
<li><b>Use <code>$1</code> or <code>$&lt;name&gt;</code></b> in the replacement to insert a captured group; <code>$&amp;</code> inserts the whole match.</li>
<li><b>Patterns that backtrack a lot</b>, like <code>(a+)+$</code>, can take seconds or minutes on some input. The tester runs your pattern in a background worker and stops it after two seconds so the page doesn't freeze. Code in production gets no such protection.</li></ul>
<p>Your pattern and text stay in your browser.</p>
""",
    faq=[("Which regex flavour does this tester use?", "JavaScript's built-in engine, the same one used by browsers and Node.js. Other languages are similar but differ in details."),
         ("How do I use a capture group in the replacement?", "Use <code>$1</code> for the first group, <code>$&lt;name&gt;</code> for a named group, and <code>$&amp;</code> for the whole match."),
         ("Why did the tester stop my pattern?", "It ran for more than two seconds, usually because of catastrophic backtracking. Make nested quantifiers such as <code>(a+)+</code> more specific.")])

add("regex-patterns", ["common.js", "regex-patterns.js"],
    slug="regex-patterns", name="Regex Pattern Library",
    short="Tested regex for email, IPs, UUIDs, dates, Saudi and UAE phones, IBAN and Emirates ID, with code to copy.",
    keywords=["regex patterns", "email regex", "iban regex", "saudi phone number regex", "uae mobile regex", "emirates id regex", "uuid regex"],
    title="Regex Pattern Library: Email, IBAN, Saudi & UAE Phone, UUID, IP | Toolboxar",
    meta="Tested regular expressions for email, URLs, IPv4 and IPv6, UUID, semver, dates, Saudi and UAE mobile numbers, IBAN with checksum and Emirates ID, with code for JavaScript, Python, Java and Kotlin.",
    h1="Regex Pattern Library", sub="Tested regular expressions for the values developers validate most, with code to copy.",
    related=["regex-tester", "url-encoder-decoder", "uuid-generator", "jsonpath-tester", "password-generator"],
    content="""
<p>Ready-made regular expressions for the things developers validate most: email, URLs, IP addresses, UUIDs, semantic versions, dates, Saudi and UAE mobile numbers, IBANs and Emirates ID numbers. Each comes with an explanation, sample values to test against, and code to copy for JavaScript, Python or Java and Kotlin.</p>
<h2>How to use the library</h2>
<ol><li>Pick a pattern from the list.</li>
<li>Read what it accepts, then try your own values under <b>Test it: one value per line</b>.</li>
<li>Choose <b>JavaScript</b>, <b>Python</b> or <b>Java / Kotlin</b> and copy the code, or press <b>Open in the regex tester</b> to experiment with it in the <a href="/regex-tester/">regex tester</a>.</li></ol>
<h2>Regex alone isn't validation</h2>
<ul><li><b>Some checks need code.</b> A regex can't know that February has 28 or 29 days, or that an IBAN's check digits are right. Where that matters, the library runs a second check and shows the result for each line.</li>
<li><b>Format isn't existence.</b> A well-formed phone number or Emirates ID may still not exist. Confirm with the user (an SMS code, an email link) or with the issuing system.</li>
<li><b>Normalise first.</b> Strip spaces, dashes and brackets from phone numbers and IBANs before testing, and convert Arabic-Indic digits (٠–٩) to 0–9 if users may type them.</li>
<li><b>Anchor your patterns.</b> Most patterns here start with <code>^</code> and end with <code>$</code>, so they check the whole value. Without them, <code>abc123</code> would &ldquo;contain&rdquo; a valid number.</li></ul>
<h2>Using the patterns in code</h2>
<ul><li><b>JavaScript</b>: <code>/pattern/flags.test(value)</code>. For the Arabic pattern keep the <code>u</code> flag.</li>
<li><b>Python</b>: <code>re.fullmatch(pattern, value)</code>; with <code>re.compile(r"…")</code> as copied, use <code>.match()</code> or <code>.fullmatch()</code>.</li>
<li><b>Java and Kotlin</b>: <code>Pattern.compile("…").matcher(value).matches()</code>. The copied string has its backslashes doubled for a Java string literal; in Kotlin you can paste the original into a raw string (<code>\"\"\"…\"\"\"</code>).</li></ul>
<p>To change a pattern or see its capture groups and replacements, use <b>Open in the regex tester</b>, which loads the pattern and the sample values into the <a href="/regex-tester/">regex tester</a>.</p>
""",
    faq=[("Is there a regex that fully validates email addresses?", "Not a practical one. The pattern here catches typos in normal addresses. Confirm an address really works by sending a verification link."),
         ("Does the IBAN pattern check the check digits?", "Yes. The regex checks the format, and the library runs the IBAN checksum (mod 97) as a second step for each value you test."),
         ("Do the Saudi and UAE phone patterns accept +966 and +971?", "Yes, with or without the country code. Strip spaces and dashes first, and convert Arabic-Indic digits if users may type them.")])

add("git-commands", ["common.js"],
    slug="git-commands", name="Git Commands Cheat Sheet",
    short="Find the Git command you need, from branching to undoing mistakes, with warnings on risky ones.",
    keywords=["git commands", "git cheat sheet", "undo git commit", "rename git branch", "git stash", "git reset"],
    title="Git Commands Cheat Sheet: Searchable, with Undo & Risk Warnings | Toolboxar",
    meta="A searchable reference of everyday Git commands, from setup and branching to undoing mistakes, with warnings on commands that rewrite history. Copy any command in one click.",
    h1="Git Commands Cheat Sheet", sub="Everyday Git commands grouped by task. Search for what you want to do and copy the command.",
    related=["gitignore-generator", "diff-checker", "cron-expression-builder", "regex-tester", "http-status-codes"],
    content="""
<p>The Git commands developers reach for most, grouped by task. Search for what you want to do, such as &ldquo;undo commit&rdquo; or &ldquo;rename branch&rdquo;, and copy the command.</p>
<h2>Before you run a risky command</h2>
<ul><li><b>Commands marked &ldquo;rewrites history&rdquo;</b> change existing commits. That's fine on a branch only you use, but on a shared branch other people's copies stop matching yours.</li>
<li><b>Commands marked &ldquo;danger&rdquo;</b> can throw away work that isn't committed anywhere. Run <code>git status</code> first, and <code>git stash</code> if in doubt.</li>
<li><b>Almost nothing is truly lost once committed.</b> <code>git reflog</code> lists the commits your branch pointed to recently, so you can return to them with <code>git reset --hard &lt;commit&gt;</code> or <code>git switch -c rescue &lt;commit&gt;</code>.</li>
<li>Replace placeholders such as <code>&lt;branch&gt;</code> and <code>&lt;commit&gt;</code> before running a command.</li></ul>
<p>Starting a new repository? Make its ignore file with the <a href="/gitignore-generator/">.gitignore generator</a>.</p>
""" + sources("git-commands"),
    faq=[("How do I undo the last commit but keep my changes?", "Run <code>git reset --soft HEAD~1</code>. The commit is removed and its changes stay staged. If you've already pushed it, use <code>git revert</code> instead."),
         ("How do I rename a branch?", "Run <code>git branch -m old-name new-name</code>. If it was pushed, push the new name and delete the old one on the remote."),
         ("I ran git reset --hard by mistake. Can I get my work back?", "If it was committed, yes: find the commit in <code>git reflog</code> and reset or switch to it. Uncommitted changes can't be recovered this way.")])

add("gitignore-generator", ["common.js", "gitignore-generator.js"],
    slug="gitignore-generator", name=".gitignore Generator",
    short="Combine GitHub's 300+ .gitignore templates for your languages, frameworks, editors and systems into one file.",
    keywords=["gitignore generator", ".gitignore template", "android gitignore", "flutter gitignore", "xcode gitignore", "node gitignore"],
    title=".gitignore Generator (300+ GitHub Templates: Android, iOS, Flutter, Node) | Toolboxar",
    meta="Create a .gitignore file from GitHub's 300+ official templates. Combine languages, frameworks, editors and operating systems, with repeated lines removed. Android, Xcode, Flutter, Node and more.",
    h1=".gitignore Generator", sub="Combine GitHub's official templates for your stack into one clean .gitignore file.",
    related=["git-commands", "diff-checker", "regex-tester", "json-formatter", "uuid-generator"],
    content="""
<p>Build a <code>.gitignore</code> file for your project from GitHub's own templates: pick languages, frameworks, editors and operating systems, and combine them into one file with repeated lines removed. There are over 300 templates, including Android, Swift and Xcode, Flutter, React Native, Node, Python, Unity and Visual Studio Code.</p>
<h2>How to use it</h2>
<ol><li>Search for each part of your project: the language (<code>Node</code>, <code>Kotlin</code>), the build tool (<code>Gradle</code>), the framework (<code>Flutter</code>), your editor (<code>VisualStudioCode</code>, <code>JetBrains</code>) and the operating systems your team uses (<code>macOS</code>, <code>Windows</code>). The quick picks fill in common mobile and web stacks.</li>
<li>Add your own lines under <b>Your own lines</b>, such as local environment files or build folders specific to your project.</li>
<li><b>Copy</b> the result or <b>Download</b> it, and save it as <code>.gitignore</code> in the root of your repository. Some browsers save the download as <code>gitignore.txt</code>; rename it to <code>.gitignore</code>.</li></ol>
<p>The link in the address bar keeps your selection, so you can share or bookmark a set of templates.</p>
<h2>Files already committed</h2>
<p>A <code>.gitignore</code> only stops <b>untracked</b> files from being added. If a file such as <code>.env</code> or <code>local.properties</code> is already in the repository, Git keeps tracking it. Remove it from the index (the file stays on disk), then commit:</p>
<pre class="formula">git rm --cached .env
git commit -m "Stop tracking .env"</pre>
<p>If the file held secrets, removing it now doesn't remove it from history, so change the secrets.</p>
<p>To see which rule ignores a file, run <code>git check-ignore -v path/to/file</code>. For more commands like these, see the <a href="/git-commands/">Git commands cheat sheet</a>.</p>
<h2>About the templates</h2>
<p>The templates come from <a href="https://github.com/github/gitignore" rel="nofollow noopener">github/gitignore</a>, the collection GitHub uses when you create a repository, released under the CC0 public domain dedication. Each section of the generated file names the template it came from. The copy here is refreshed from that repository with a script, and the date of the copy is shown under the result.</p>
""",
    faq=[("Why is a file still tracked after I added it to .gitignore?", ".gitignore only affects untracked files. Run <code>git rm --cached &lt;file&gt;</code> and commit to stop tracking it; the file stays on your disk."),
         ("Where do the templates come from?", "From github/gitignore, the official collection GitHub offers when you create a repository. It's released under CC0."),
         ("Can I combine several templates?", "Yes. Pick as many as you need; duplicate lines are removed and each section names its template.")])
