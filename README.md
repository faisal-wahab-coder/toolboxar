# Toolboxar.com

Static site generator for https://toolboxar.com — free online calculators and tools.

- `python3 build.py` builds the full site into `dist/` (needs `pip install -r requirements.txt`, which pins python-holidays so holiday pages only change on purpose; fetches daily exchange rates from the npm registry into `data/currency/`, falling back to the cache when offline)
- Tools live in `tools_*.py` (one dict per tool: UI, JS, explanatory content, FAQ)
- `config.json` holds GA4 ID, AdSense publisher ID and ad slot IDs (empty until approved)
- Static pages (About, Privacy, Terms...) are in `pages.py`
- Deployed to SiteGround hosting (public_html)
