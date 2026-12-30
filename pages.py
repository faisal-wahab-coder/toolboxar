import json, os
CFG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")))
EMAIL = CFG.get("contact_email", "contact@toolboxar.com")
UPDATED = "December 9, 2026"

PAGES = {
"about": ("About Toolboxar", "About Toolboxar: who builds these free online calculators and tools, how results are checked, and why files and text you enter stay on your device.", f"""
<p>Toolboxar is a free library of online calculators, converters and file utilities. We started it because simple everyday tasks — figuring out a loan payment, resizing a photo for a form, merging two PDFs, counting the words in an essay — too often mean wading through sign-up walls, watermarks, upload limits and pop-ups.</p>
<h2>What we believe</h2>
<ul>
<li><b>Free and instant.</b> Every tool on Toolboxar is free to use with no account required.</li>
<li><b>Private by design.</b> Most of our tools run entirely in your web browser. Files you drop into our image and PDF tools are processed on your own device and are never uploaded to a server.</li>
<li><b>Transparent math.</b> Every calculator page explains the formula it uses, walks through a worked example and lists its limitations, so you can check the result yourself.</li>
<li><b>Fast on any device.</b> Pages are lightweight and work on phones, tablets and desktops.</li>
</ul>
<h2>Who builds Toolboxar</h2>
<p>Toolboxar is built and run by Faisal Wahab, a Senior Software Engineer and Tech Lead who builds mobile and Smart TV apps. His portfolio and his tools for TV and streaming developers are at <a href="https://www.faisalwahab.com/">www.faisalwahab.com</a>.</p>
<h2>Open-source software</h2>
<p>Some developer tools use open-source libraries: jsdiff (diff checker), marked and DOMPurify (Markdown previewer) and zxing-cpp through zxing-wasm (QR code scanner). Their licences are listed in full in <a href="/assets/tools/vendor/LICENSES.txt">LICENSES.txt</a>.</p>
<h2>How we keep it free</h2>
<p>Toolboxar is supported by advertising. Ads never block a tool from working, and we reserve space for them so the page does not jump around while you use it.</p>
<h2>Accuracy</h2>
<p>We test our calculators against published formulas and independent references. Results are estimates for informational purposes only and are not financial, medical, tax or legal advice. If you spot an error, please <a href="/contact/">tell us</a> and we will fix it quickly.</p>
"""),
"contact": ("Contact Us", "Contact the Toolboxar team to report a wrong result or a bug, suggest a new calculator or tool, or ask about partnerships. We reply by email.", f"""
<p>We'd love to hear from you — whether you found a bug, want to suggest a new tool, or have a question about how a calculator works.</p>
<p>Write to the address that fits your message, so it reaches the right person quickly:</p>
<ul>
<li><b>General questions and tool suggestions:</b> <a href="mailto:contact@toolboxar.com">contact@toolboxar.com</a></li>
<li><b>A tool isn't working or gives a wrong result:</b> <a href="mailto:techsupport@toolboxar.com">techsupport@toolboxar.com</a></li>
<li><b>Partnerships, press and using our data:</b> <a href="mailto:partnerships@toolboxar.com">partnerships@toolboxar.com</a></li>
<li><b>Privacy and data requests:</b> <a href="mailto:privacy@toolboxar.com">privacy@toolboxar.com</a></li>
<li><b>Information about Toolboxar:</b> <a href="mailto:info@toolboxar.com">info@toolboxar.com</a></li>
</ul>
<p>We usually reply within two business days. When reporting a problem with a tool, please include the page address, the values you entered and the browser you were using.</p>
<h2>Suggest a tool</h2>
<p>Many of our tools started as reader suggestions. Send us the task you are trying to do and we'll consider building it.</p>
"""),
"privacy-policy": ("Privacy Policy", "How Toolboxar handles your data: tools run in your browser, what Google Analytics and advertising cookies collect, and how to opt out.", f"""
<p><i>Last updated: {UPDATED}</i></p>
<p>This Privacy Policy explains how Toolboxar ("we", "us"), operating toolboxar.com, collects, uses and protects information when you use our website.</p>
<h2>1. Data you enter into tools</h2>
<p>Most Toolboxar tools run entirely in your browser using JavaScript. Numbers you type into calculators, text you paste into text tools and files you add to image or PDF tools are processed locally on your device and <b>are not sent to or stored on our servers</b>. Some tools may remember your last inputs in your browser's local storage for convenience; you can clear this at any time in your browser settings. The one exception is the <a href="/link-preview-checker/">link preview checker</a>: browsers can't read other websites directly, so when you enter a web address there, our server fetches that public page's HTML and its share image's size and sends the result back to your browser. We don't log the addresses or results; to prevent abuse we keep a count of requests per visitor, under an anonymised (hashed) IP address, for five minutes. If you paste HTML instead of an address, nothing is sent.</p>
<h2>2. Information collected automatically</h2>
<p>Like most websites, our hosting provider and analytics tools may automatically collect standard technical information such as your IP address, browser type, device type, referring pages, pages visited and the date and time of your visit. We use Google Analytics to understand how visitors use the site so we can improve it. It records anonymous usage events such as which tool was used, which button or link was clicked, whether a result appeared, which question was opened, how far a page was scrolled, words typed into the site's own tool search box, and the type and number of files chosen. It never receives the numbers, text or files you enter into a tool: those stay in your browser. Google Analytics uses cookies; you can learn more at <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">How Google uses data when you use our partners' sites or apps</a>.</p>
<h2>3. Cookies and advertising</h2>
<p>We use third-party advertising companies, including Google, to serve ads when you visit our website. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to our site and/or other sites on the Internet.</p>
<p>You may opt out of personalized advertising by visiting <a href="https://adssettings.google.com" rel="nofollow">Google Ads Settings</a>, or opt out of some third-party vendors' use of cookies for personalized advertising by visiting <a href="https://www.aboutads.info/choices" rel="nofollow">www.aboutads.info</a>. Visitors in the European Economic Area, the UK and Switzerland will be asked for consent through a certified consent management platform before personalized ads or non-essential cookies are used.</p>
<h2>4. How we use information</h2>
<ul><li>To operate, maintain and improve the website and its tools;</li><li>To measure traffic and understand which tools are useful;</li><li>To display advertising that keeps the site free;</li><li>To respond to messages you send us.</li></ul>
<h2>5. Sharing</h2>
<p>We do not sell your personal information. We share limited technical data only with service providers that help us run the site (hosting, analytics and advertising partners), under their own privacy policies.</p>
<h2>6. Your rights</h2>
<p>Depending on where you live (for example under the GDPR or the CCPA/CPRA), you may have the right to access, correct or delete personal data, and to object to or restrict certain processing. To make a request, email <a href="mailto:privacy@toolboxar.com">privacy@toolboxar.com</a>.</p>
<h2>7. Children</h2>
<p>Toolboxar is not directed at children under 13, and we do not knowingly collect personal information from children.</p>
<h2>8. Changes</h2>
<p>We may update this policy from time to time. The "last updated" date at the top shows when it was last changed.</p>
<h2>9. Contact</h2>
<p>Questions about this policy: <a href="mailto:privacy@toolboxar.com">privacy@toolboxar.com</a>.</p>
"""),
"terms": ("Terms of Use", "Terms of use for Toolboxar: using the free tools and calculators, accuracy of results, acceptable use, intellectual property and liability.", f"""
<p><i>Last updated: {UPDATED}</i></p>
<p>By using toolboxar.com you agree to these Terms of Use. If you do not agree, please do not use the site.</p>
<h2>Use of the tools</h2>
<p>Toolboxar provides free online tools "as is" and "as available". You may use them for personal and commercial purposes. You are responsible for the content and files you process and for making sure you have the right to use them.</p>
<h2>No professional advice</h2>
<p>Calculators and tools provide estimates for general information only. They are not financial, investment, tax, medical, legal or other professional advice. Always confirm important decisions with a qualified professional.</p>
<h2>Acceptable use</h2>
<p>You agree not to misuse the site, including attempting to disrupt it, scrape it at a harmful rate, or use it for unlawful purposes.</p>
<h2>Limitation of liability</h2>
<p>To the maximum extent permitted by law, Toolboxar is not liable for any loss or damage arising from your use of, or inability to use, the site or the results it produces.</p>
<h2>Third-party links and ads</h2>
<p>The site displays third-party advertising and may link to other websites. We are not responsible for their content or practices.</p>
<h2>Changes</h2>
<p>We may update these terms at any time. Continued use of the site means you accept the updated terms. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
"""),
"disclaimer": ("Disclaimer", "Toolboxar results are estimates for general information, not financial, tax, medical or legal advice. Check important numbers with a professional.", f"""
<p>All calculators, converters and tools on Toolboxar are provided for general informational and educational purposes only.</p>
<p><b>Financial calculators</b> use standard formulas and the inputs you provide. Actual loan terms, taxes, insurance, fees and rates offered by lenders will differ. Speak with a licensed financial professional before making financial decisions.</p>
<p><b>Health calculators</b> (such as BMI and calorie estimates) are based on published population formulas and do not account for individual medical circumstances. They are not a diagnosis. Consult a doctor or registered dietitian for personal advice.</p>
<p><b>File tools</b> process files in your browser. Always keep a copy of your original files.</p>
<p>While we work hard to keep every tool accurate, we make no warranties about completeness or accuracy. If you find a mistake, please <a href="/contact/">let us know</a>.</p>
"""),
}
