"""Stroke icons (24x24, Lucide-style paths) for tools and categories."""

P = {
 "braces": '<path d="M8 3H7a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2 2 2 0 0 1 2 2v4a2 2 0 0 0 2 2h1M16 3h1a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2 2 2 0 0 0-2 2v4a2 2 0 0 1-2 2h-1"/>',
 "tags": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
 "database": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>',
 "send": '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
 "terminal": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3M13 15h4"/>',
 "badge": '<path d="M12 2 4 6v6c0 5 3.4 8.7 8 10 4.6-1.3 8-5 8-10V6z"/><path d="m9 12 2 2 4-4"/>',
 "regex": '<path d="M17 3v10M12.7 5.5l8.6 5M12.7 10.5l8.6-5"/><rect x="3" y="15" width="6" height="6" rx="1"/>',
 "branch": '<circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><circle cx="18" cy="8" r="2"/><path d="M6 7v10M18 10c0 4-6 3-11.5 7.5"/>',
 "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.1 0 2-.9 2-2 0-.5-.2-1-.5-1.3-.3-.4-.5-.8-.5-1.3 0-1.1.9-2 2-2h2.3A4.7 4.7 0 0 0 22 9.7C22 6 17.5 3 12 3z"/><circle cx="7.5" cy="11.5" r="1"/><circle cx="10" cy="7.5" r="1"/><circle cx="15" cy="7.5" r="1"/>',
 "gradient": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M3 15 15 3M3 21 21 3M9 21 21 9"/>',
 "diff": '<path d="M6 3v12M3 9h6M15 6h6M18 15a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM6 21a3 3 0 1 0 0-6"/>',
 "scan": '<path d="M3 7V4a1 1 0 0 1 1-1h3M17 3h3a1 1 0 0 1 1 1v3M21 17v3a1 1 0 0 1-1 1h-3M7 21H4a1 1 0 0 1-1-1v-3M7 12h10"/>',
 "link": '<path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
 "markdown": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M6 15V9l3 3 3-3v6M16 9v6M14 13l2 2 2-2"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M10 4v16"/>',
 "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
 "quote": '<path d="M4 6h16M4 10h16M4 14h10M4 18h7"/>',
 "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 "coins": '<circle cx="9" cy="9" r="6"/><path d="M15.5 9.5a6 6 0 1 1-6 6"/>',
 "car": '<path d="M5 17h14M5 17a2 2 0 1 0 4 0M15 17a2 2 0 1 0 4 0M3 17v-5l2-5h14l2 5v5"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "snow": '<path d="M12 2v20M4.9 6.9l14.2 10.2M19.1 6.9 4.9 17.1"/>',
 "scale": '<path d="M12 3v18M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "palm": '<path d="M12 21V11M12 11C9 6 4 7 3 9M12 11c3-5 8-4 9-2M12 11c-1-4-4-7-7-7M12 11c1-4 4-7 7-7"/>',
 "percent": '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
 "cake": '<path d="M4 21h16v-8H4zM4 16c2 1 4 1 6 0s4-1 6 0 4 1 4 0M12 13V9M12 6V4"/>',
 "calendar": '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/>',
 "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4M9 2h6"/>',
 "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/>',
 "heart": '<path d="M12 20s-8-4.5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6.5-8 11-8 11z"/>',
 "flame": '<path d="M12 21a7 7 0 0 0 7-7c0-4-3-6-4-10-2 2-3 4-3 6-1-1-2-2-2-4-2 2-5 5-5 8a7 7 0 0 0 7 7z"/>',
 "shrink": '<path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/>',
 "resize": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M3 9h18"/>',
 "swap": '<path d="M7 4 3 8l4 4M3 8h14M17 20l4-4-4-4M21 16H7"/>',
 "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
 "image": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 17-5-5-9 7"/>',
 "file": '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/>',
 "merge": '<path d="M6 3v6a6 6 0 0 0 6 6h6M18 15l-3-3M18 15l-3 3M6 21v-4"/>',
 "fileDown": '<path d="M6 2h9l5 5v15H6z"/><path d="M12 11v6M9 14l3 3 3-3"/>',
 "code": '<path d="M8 4 3 12l5 8M16 4l5 8-5 8"/>',
 "lock": '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "qr": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3h-3zM18 18h3v3h-3z"/>',
 "hash": '<path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/>',
 "type": '<path d="M4 7V4h16v3M9 20h6M12 4v16"/>',
 "text": '<path d="M4 6h16M4 12h16M4 18h10"/>',
 "ruler": '<path d="M3 17 17 3l4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
 "exchange": '<circle cx="12" cy="12" r="9"/><path d="M8 10h8l-2.5-2.5M16 14H8l2.5 2.5"/>',
 "refresh": '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M3 21v-5h5"/>',
 "receipt": '<path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
 "wallet": '<path d="M19 7V5a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2"/><path d="M3 6v12a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-3"/>',
 "inflation": '<path d="M10 3v18M13.5 7H8.3a2.3 2.3 0 0 0 0 4.6h3.4a2.3 2.3 0 0 1 0 4.6H6"/><path d="M19 20V5M16 8l3-3 3 3"/>',
 "tip": '<circle cx="12" cy="12" r="9"/><path d="M15 9l-6 6"/><circle cx="9.5" cy="9.5" r=".6"/><circle cx="14.5" cy="14.5" r=".6"/>',
 "taxform": '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h6M9 17h3M15 16.5l1.5 1.5 3-3"/>',
 "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
 "fileImage": '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><circle cx="10" cy="12" r="1.5"/><path d="m20 18-4-4-7 7"/>',
 "crop": '<path d="M6 2v14a2 2 0 0 0 2 2h14"/><path d="M18 22V8a2 2 0 0 0-2-2H2"/>',
 "rotate": '<path d="M21 12a9 9 0 1 1-3-6.7L21 8"/><path d="M21 3v5h-5"/>',
 "signature": '<path d="M3 17c2-4 4-9 6-9s-1 9 1 9 3-5 5-5 0 4 2 4 3-2 4-2"/><path d="M3 21h18"/>',
 "fraction": '<circle cx="12" cy="5.5" r="1.5"/><path d="M5 12h14"/><circle cx="12" cy="18.5" r="1.5"/>',
 "bell": '<path d="M3 20h18"/><path d="M3 19c3 0 4-13 9-13s6 13 9 13"/><path d="M12 6v14"/>',
 "weights": '<path d="M5 20v-8M11 20V5M17 20v-6M2 20h20"/><path d="M2 10h20" stroke-dasharray="2 2"/>',
 "stroller": '<path d="M4 6h3l2 7h10a7 7 0 0 0-7-7v7"/><circle cx="9" cy="19" r="2"/><circle cx="17" cy="19" r="2"/>',
 "pie": '<path d="M21 12A9 9 0 1 1 12 3v9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',
 "calweek": '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4M7 14h10"/>',
 "grid": '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
}

TOOL = {
 "mortgage-calculator": "home", "loan-calculator": "coins", "auto-loan-calculator": "car",
 "compound-interest-calculator": "trend", "credit-card-payoff-calculator": "card", "debt-payoff-calculator": "snow",
 "debt-to-income-calculator": "scale", "rent-vs-buy-calculator": "key", "salary-to-hourly-calculator": "clock",
 "retirement-calculator": "palm", "percentage-calculator": "percent", "age-calculator": "cake",
 "date-difference-calculator": "calendar", "time-card-calculator": "timer", "gpa-calculator": "cap",
 "grade-calculator": "pen", "bmi-calculator": "heart", "calorie-calculator": "flame",
 "image-compressor": "shrink", "image-resizer": "resize", "image-converter": "swap", "heic-to-jpg": "phone",
 "jpg-to-pdf": "image", "merge-pdf": "merge", "compress-pdf": "fileDown", "json-formatter": "code",
 "base64-encoder-decoder": "hash", "qr-code-generator": "qr", "password-generator": "lock",
 "uuid-generator": "hash", "hash-generator": "hash", "xml-formatter": "tags", "yaml-to-json": "swap", "json-to-typescript": "braces", "json-schema-validator": "badge", "jsonpath-tester": "search", "sql-formatter": "database", "http-status-codes": "server", "api-request-builder": "send", "curl-to-code": "terminal", "jwt-decoder": "key", "html-entity-encoder-decoder": "code", "html-formatter": "tags", "cron-expression-builder": "clock", "regex-tester": "regex", "regex-patterns": "list", "git-commands": "branch", "gitignore-generator": "file", "color-converter": "palette", "css-gradient-generator": "gradient", "lorem-ipsum-generator": "quote", "markdown-preview": "markdown", "unix-timestamp-converter": "clock", "url-encoder-decoder": "link", "diff-checker": "diff", "qr-code-scanner": "scan", "favicon-generator": "star", "csv-to-json-converter": "table", "link-preview-checker": "share", "word-counter": "text", "case-converter": "type", "unit-converter": "ruler", "currency-converter": "exchange", "refinance-break-even-calculator": "refresh", "car-lease-calculator": "car", "sales-tax-calculator": "receipt", "paycheck-calculator": "wallet", "inflation-calculator": "inflation", "tip-calculator": "tip", "tax-refund-calculator": "taxform", "split-pdf": "scissors", "pdf-to-jpg": "fileImage", "crop-image": "crop", "rotate-image": "rotate", "sign-pdf": "signature", "fraction-calculator": "fraction", "standard-deviation-calculator": "bell", "weighted-average-calculator": "weights", "due-date-calculator": "stroller", "macro-calculator": "pie", "week-number-calculator": "calweek",
}
CAT = {"finance": "coins", "everyday": "calendar", "health": "heart", "image": "image", "pdf": "file",
       "developer": "code", "text": "text", "generators": "qr", "converters": "ruler"}

def svg(name, size=24):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P.get(name, P["grid"])}</svg>')

def tool_icon(slug, cat, size=24):
    return svg(TOOL.get(slug, CAT.get(cat, "grid")), size)

def cat_icon(cat, size=24):
    return svg(CAT.get(cat, "grid"), size)

LOGO = ('<svg class="logo-mark" width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true">'
        '<rect x="0" y="0" width="18" height="18" rx="5" fill="currentColor"/>'
        '<rect x="23" y="0" width="18" height="18" rx="5" fill="currentColor"/>'
        '<rect x="46" y="0" width="18" height="18" rx="9" fill="currentColor"/>'
        '<rect x="23" y="23" width="18" height="18" rx="5" fill="currentColor"/>'
        '<rect x="23" y="46" width="18" height="18" rx="5" fill="#a3e635"/></svg>')

def logo(size=28):
    return LOGO.format(s=size)
