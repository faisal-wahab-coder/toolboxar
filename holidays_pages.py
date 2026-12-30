"""Public holiday pages: /holidays/ hub + /holidays/<country>-<year>/ pages.
Data: python-holidays (open source, MIT). Built at build time — no API calls from visitors.
"""
import datetime, json, re, html
import holidays as pyhol
from icons import svg

YEARS = [2027]
esc = html.escape

# code, slug, name, region, holiday-library kwargs, regional note
COUNTRIES = [
    ("SA", "saudi-arabia", "Saudi Arabia", "Middle East & North Africa", {}, None),
    ("AE", "uae", "United Arab Emirates", "Middle East & North Africa", {}, "Private-sector holidays usually match these dates; individual emirates may add local days."),
    ("QA", "qatar", "Qatar", "Middle East & North Africa", {}, None),
    ("KW", "kuwait", "Kuwait", "Middle East & North Africa", {}, None),
    ("OM", "oman", "Oman", "Middle East & North Africa", {}, None),
    ("BH", "bahrain", "Bahrain", "Middle East & North Africa", {}, None),
    ("JO", "jordan", "Jordan", "Middle East & North Africa", {}, None),
    ("EG", "egypt", "Egypt", "Middle East & North Africa", {}, None),
    ("TR", "turkey", "Turkey", "Middle East & North Africa", {}, None),
    ("MA", "morocco", "Morocco", "Middle East & North Africa", {}, None),
    ("PK", "pakistan", "Pakistan", "South Asia", {}, "Provinces can announce extra local holidays."),
    ("IN", "india", "India", "South Asia", {}, "This list follows central-government (gazetted) holidays. Each state adds its own holidays, so check your state government's list too."),
    ("BD", "bangladesh", "Bangladesh", "South Asia", {}, None),
    ("LK", "sri-lanka", "Sri Lanka", "South Asia", {}, None),
    ("NP", "nepal", "Nepal", "South Asia", {}, None),
    ("PH", "philippines", "Philippines", "Asia-Pacific", {}, None),
    ("ID", "indonesia", "Indonesia", "Asia-Pacific", {}, "The government also announces collective leave days (cuti bersama) each year, which are not included here."),
    ("MY", "malaysia", "Malaysia", "Asia-Pacific", {}, "These are national holidays. Each state has extra holidays of its own."),
    ("SG", "singapore", "Singapore", "Asia-Pacific", {}, None),
    ("JP", "japan", "Japan", "Asia-Pacific", {}, None),
    ("KR", "south-korea", "South Korea", "Asia-Pacific", {}, None),
    ("CN", "china", "China", "Asia-Pacific", {}, "China also schedules make-up working days on some weekends around long holidays; these are announced by the State Council each year."),
    ("AU", "australia", "Australia", "Asia-Pacific", {}, "These are national public holidays. Each state and territory adds its own, such as the King's Birthday and Labour Day, on different dates."),
    ("NZ", "new-zealand", "New Zealand", "Asia-Pacific", {}, "Each region also has its own Anniversary Day, not listed here."),
    ("NG", "nigeria", "Nigeria", "Africa", {}, None),
    ("KE", "kenya", "Kenya", "Africa", {}, None),
    ("ZA", "south-africa", "South Africa", "Africa", {}, None),
    ("GB", "uk", "United Kingdom", "Europe", {"subdiv": "ENG"}, "These are the bank holidays for England and Wales. Scotland and Northern Ireland have some different dates."),
    ("IE", "ireland", "Ireland", "Europe", {}, None),
    ("DE", "germany", "Germany", "Europe", {}, "These are nationwide holidays. Each German state adds its own, such as Epiphany or Corpus Christi."),
    ("FR", "france", "France", "Europe", {}, None),
    ("ES", "spain", "Spain", "Europe", {}, "These are national holidays. Each autonomous community adds regional days."),
    ("IT", "italy", "Italy", "Europe", {}, "Each city also celebrates its own patron saint's day."),
    ("NL", "netherlands", "Netherlands", "Europe", {}, None),
    ("BE", "belgium", "Belgium", "Europe", {}, None),
    ("AT", "austria", "Austria", "Europe", {}, None),
    ("SE", "sweden", "Sweden", "Europe", {}, None),
    ("NO", "norway", "Norway", "Europe", {}, None),
    ("PL", "poland", "Poland", "Europe", {}, None),
    ("US", "usa", "United States", "Americas", {}, "These are the US federal holidays. States, schools and employers may observe a different set."),
    ("CA", "canada", "Canada", "Americas", {}, "These are the national statutory holidays. Each province adds its own, such as Family Day, Victoria Day or Civic Holiday."),
    ("BR", "brazil", "Brazil", "Americas", {}, "States and cities add their own holidays, and Carnival is an optional day in many places."),
    ("MX", "mexico", "Mexico", "Americas", {}, None),
    ("AR", "argentina", "Argentina", "Americas", {}, None),
]
REGIONS = ["Middle East & North Africa", "South Asia", "Asia-Pacific", "Africa", "Europe", "Americas"]
DAYN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
ISLAMIC = re.compile(r"Eid|Arafah|Islamic New Year|Hijri|Ashura|Prophet|Mawlid|Isra|Ramadan|Laylat|Muharram", re.I)

def flag(code):
    return "".join(chr(0x1F1E6 + ord(ch) - 65) for ch in code)

def fmt(d):
    return d.strftime("%a %-d %b %Y")

def base_name(n):
    n = re.sub(r"\s*\((observed|estimated)\)", "", n)
    n = re.sub(r"\s*\((Second|Third|Fourth) Day\)", "", n)
    n = re.sub(r"\s+Holiday$", "", n)
    return n.strip()

def get_data(code, year, kw):
    h = pyhol.country_holidays(code, years=year, language="en_US", **kw)
    weekend = set(h.weekend)
    days = []
    for d, names in sorted(h.items()):
        for n in names.split("; "):
            days.append({"date": d, "name": n, "base": base_name(n),
                         "observed": "(observed)" in n, "estimated": "(estimated)" in n or bool(ISLAMIC.search(n))})
    # group consecutive entries of the same holiday (e.g. 4-day Eid break)
    groups = []
    for x in days:
        g = groups[-1] if groups else None
        if g and g["base"] == x["base"] and (x["date"] - g["days"][-1]["date"]).days <= 3:
            g["days"].append(x)
        else:
            groups.append({"base": x["base"], "days": [x]})
    for g in groups:
        g["start"], g["end"] = g["days"][0]["date"], g["days"][-1]["date"]
        g["estimated"] = any(x["estimated"] for x in g["days"])
        g["n"] = len({x["date"] for x in g["days"]})
    off_dates = {x["date"] for x in days}
    return h, weekend, days, groups, off_dates

def breaks(year, weekend, off_dates):
    """Runs of 3+ consecutive days off that include a holiday, plus 1-day bridge opportunities."""
    d0, d1 = datetime.date(year, 1, 1), datetime.date(year, 12, 31)
    is_off = lambda d: d.weekday() in weekend or d in off_dates
    runs, d = [], d0
    while d <= d1:
        if is_off(d):
            s = d
            while d + datetime.timedelta(1) <= d1 and is_off(d + datetime.timedelta(1)):
                d += datetime.timedelta(1)
            if (d - s).days + 1 >= 3 and any(s + datetime.timedelta(i) in off_dates for i in range((d - s).days + 1)):
                runs.append((s, d))
        d += datetime.timedelta(1)
    # bridges: a single working day between two off-blocks (at least one containing a holiday)
    bridges, d = [], d0 + datetime.timedelta(1)
    while d < d1:
        if not is_off(d) and is_off(d - datetime.timedelta(1)) and is_off(d + datetime.timedelta(1)):
            s = d - datetime.timedelta(1)
            while s - datetime.timedelta(1) >= d0 and is_off(s - datetime.timedelta(1)):
                s -= datetime.timedelta(1)
            e = d + datetime.timedelta(1)
            while e + datetime.timedelta(1) <= d1 and is_off(e + datetime.timedelta(1)):
                e += datetime.timedelta(1)
            span = [s + datetime.timedelta(i) for i in range((e - s).days + 1)]
            if any(x in off_dates for x in span) and len(span) >= 4:
                bridges.append((d, s, e, len(span)))
        d += datetime.timedelta(1)
    return runs, bridges

def weekend_text(weekend):
    w = sorted(weekend)
    return " and ".join(DAYN[i] for i in w) if w else "none"

def subdiv_name(cls, code):
    al = cls.get_subdivision_aliases().get(code, []) if hasattr(cls, "get_subdivision_aliases") else []
    names = [a for a in al if not (a.isupper() and len(a) <= 4)]
    return names[0] if names else code

def regional(code, y, kw, national_off):
    """Extra holidays by state/region (python-holidays subdivisions). Returns [(names, [(date, holiday)])] or []."""
    if kw.get("subdiv"):
        return []
    cls = pyhol.country_holidays(code, years=y)
    subs = getattr(cls, "subdivisions", ())
    nat = {(d, base_name(n)) for d, names in pyhol.country_holidays(code, years=y, language="en_US").items() for n in names.split("; ")}
    groups = {}
    for sd in subs:
        try:
            h = pyhol.country_holidays(code, years=y, subdiv=sd, language="en_US")
        except Exception:
            continue
        extra = {}
        for d, names in h.items():
            for n in names.split("; "):
                bn = base_name(n)
                if (d, bn) not in nat and bn not in extra:
                    extra[bn] = d
        key = tuple(sorted((d, n) for n, d in extra.items()))
        if key:
            groups.setdefault(key, []).append(subdiv_name(cls, sd))
    if not groups or len(groups) > 30:
        return []
    return sorted(((sorted(v), list(k)) for k, v in groups.items()), key=lambda x: x[0][0])

def compare_prev(code, y, kw):
    """Same counts as the page intro, for the year before, so the two years can be compared."""
    h, weekend, days, groups, off = get_data(code, y - 1, kw)
    runs, _ = breaks(y - 1, weekend, off)
    wd = sum(1 for d in off if d.weekday() not in weekend)
    return {"holidays": len(groups), "days": len(off), "weekday": wd, "runs": len(runs),
            "groups": {g["base"]: g for g in groups}}

def build(b):
    """b = the build module (gives head, footer, write, ad, SITE, NAME). Returns list of URLs."""
    urls = ["/holidays/"]
    pages = {}
    for code, slug, name, region, kw, note in COUNTRIES:
        for y in YEARS:
            pages[(code, y)] = get_data(code, y, kw)
    for code, slug, name, region, kw, note in COUNTRIES:
        for y in YEARS:
            urls.append(build_country(b, code, slug, name, region, note, y, pages[(code, y)], kw))
    build_hub(b, pages)
    return urls

# Currency pages for the holiday page's own currency (internal links, real pairs only)
HOL_CUR = {"SA": "sar", "AE": "aed", "PK": "pkr", "IN": "inr", "GB": "gbp", "US": "usd",
           "IE": "eur", "DE": "eur", "FR": "eur", "ES": "eur", "IT": "eur", "NL": "eur", "BE": "eur", "AT": "eur"}
HOL_PAIR = {"sar": [("sar", "pkr"), ("sar", "inr")], "aed": [("aed", "inr"), ("aed", "pkr")],
            "pkr": [("usd", "pkr"), ("sar", "pkr")], "inr": [("usd", "inr"), ("aed", "inr")],
            "gbp": [("gbp", "usd"), ("gbp", "eur")], "usd": [("usd", "eur"), ("usd", "inr")],
            "eur": [("eur", "usd"), ("eur", "gbp")]}

def money_links(code):
    c = HOL_CUR.get(code)
    lis = ""
    if c:
        lis = "".join(f'<li><a href="/currency/{a}-to-{b}/">{a.upper()} to {b.upper()} rate</a></li>' for a, b in HOL_PAIR[c])
    return lis + '<li><a href="/currency-converter/">Currency converter</a></li>'

def country_url(slug, y):
    return f"/holidays/{slug}-{y}/"

def build_country(b, code, slug, name, region, note, y, data, h_kw=None):
    h_kw = h_kw or {}
    h, weekend, days, groups, off_dates = data
    runs, bridges = breaks(y, weekend, off_dates)
    path = country_url(slug, y)
    total_days = len(off_dates)
    on_weekend = sorted(d for d in off_dates if d.weekday() in weekend)
    weekday_days = total_days - len(on_weekend)
    longest = max(runs, key=lambda r: (r[1] - r[0]).days) if runs else None
    has_isl = any(g["estimated"] for g in groups)

    # table
    rows = ""
    for g in groups:
        if g["start"] == g["end"]:
            dates = g["start"].strftime("%a %-d %b")
        elif g["start"].month == g["end"].month:
            dates = f'{g["start"].strftime("%a %-d")} – {g["end"].strftime("%a %-d %b")}'
        else:
            dates = f'{g["start"].strftime("%a %-d %b")} – {g["end"].strftime("%a %-d %b")}'
        tag = ' <span class="pill">may shift</span>' if g["estimated"] else ""
        obs = ' <span class="pill">observed</span>' if all(x["observed"] for x in g["days"]) else ""
        rows += (f'<tr data-start="{g["start"].isoformat()}" data-end="{g["end"].isoformat()}"><td><b>{esc(g["base"])}</b>{tag}{obs}</td>'
                 f'<td>{dates}</td><td>{g["n"]}</td><td class="cd"></td></tr>')

    # month summary
    months = {}
    for g in groups:
        months.setdefault(g["start"].strftime("%B"), []).append(g["base"])
    month_li = "".join(f"<li><b>{m}:</b> {esc(', '.join(dict.fromkeys(v)))}</li>" for m, v in months.items())

    runs_li = "".join(
        f'<li><b>{(e - s).days + 1} days off:</b> {s.strftime("%a %-d %b")} – {e.strftime("%a %-d %b")}'
        f' ({esc(", ".join(dict.fromkeys(g["base"] for g in groups if s <= g["start"] <= e or s <= g["end"] <= e)))})</li>'
        for s, e in runs) or "<li>No holidays join up with a weekend this year.</li>"
    bridge_li = "".join(
        f'<li>Take <b>{d.strftime("%a %-d %b")}</b> off and get <b>{n} days</b> in a row ({s.strftime("%-d %b")} – {e.strftime("%-d %b")}).</li>'
        for d, s, e, n in bridges[:8])

    intro = (f"{name} has <b>{len(groups)} public holidays</b> in {y}, giving <b>{total_days} days off</b> in total"
             f" ({weekday_days} on working days, {len(on_weekend)} on the weekend). ")
    if longest:
        intro += (f"The longest break is <b>{(longest[1] - longest[0]).days + 1} days</b>, from "
                  f"{longest[0].strftime('%A %-d %B')} to {longest[1].strftime('%A %-d %B')}. ")
    intro += f"The weekend in {name} is {weekend_text(weekend)}."

    notes = []
    if has_isl:
        notes.append("Islamic holidays follow the lunar Hijri calendar. Their dates are based on astronomical calculation and can move by a day or two once the moon is sighted and the government confirms the dates.")
    if note:
        notes.append(note)
    notes_html = "".join(f"<p>{esc(n)}</p>" for n in notes)

    # ---- year-on-year comparison (unique to each country) ----
    prev = compare_prev(code, y, h_kw)
    def diff(a, b_, unit):
        return "the same as" if a == b_ else (f"{abs(a - b_)} {unit} more than" if a > b_ else f"{abs(a - b_)} {unit} fewer than")
    cmp_li = (f"<li><b>Days off on working days:</b> {weekday_days} in {y}, {diff(weekday_days, prev['weekday'], 'day' if abs(weekday_days - prev['weekday']) == 1 else 'days')} in {y - 1} ({prev['weekday']}).</li>"
              f"<li><b>Public holidays:</b> {len(groups)} in {y} and {prev['holidays']} in {y - 1}.</li>"
              f"<li><b>Breaks of 3 days or more:</b> {len(runs)} in {y} and {prev['runs']} in {y - 1}.</li>")
    moved = []
    for g in groups:
        pg = prev["groups"].get(g["base"])
        if not pg or g["n"] != 1 or pg["n"] != 1:
            continue
        was_we, is_we = pg["start"].weekday() in weekend, g["start"].weekday() in weekend
        if was_we and not is_we:
            moved.append(f"{g['base']} falls on a {DAYN[g['start'].weekday()]} in {y} (a {DAYN[pg['start'].weekday()]} in {y - 1}), so it is a day off work this time.")
        elif is_we and not was_we:
            moved.append(f"{g['base']} falls on a {DAYN[g['start'].weekday()]} in {y} (a {DAYN[pg['start'].weekday()]} in {y - 1}), so it lands on the weekend this time.")
    cmp_li += "".join(f"<li>{esc(m)}</li>" for m in moved[:6])
    reg = regional(code, y, h_kw, off_dates)
    reg_html = ""
    if reg:
        lis = "".join(f'<li><b>{esc(", ".join(names))}:</b> ' + ", ".join(f'{esc(n)} ({d.strftime("%a %-d %b")})' for d, n in hs) + "</li>" for names, hs in reg)
        reg_html = (f"<h2>Extra regional holidays in {y}</h2><p>The table above lists national holidays. These states or regions add their own days on top:</p><ul>{lis}</ul>")

    first = groups[0] if groups else None
    faq = [
        (f"How many public holidays does {name} have in {y}?",
         f"{name} has {len(groups)} public holidays in {y}, adding up to {total_days} days off, of which {weekday_days} fall on working days."),
        (f"What is the first public holiday of {y} in {name}?",
         f"The first public holiday is {first['base']} on {first['start'].strftime('%A %-d %B %Y')}." if first else "No holidays found."),
        (f"What are the weekend days in {name}?", f"The weekend in {name} is {weekend_text(weekend)}."),
    ]
    if longest:
        faq.append((f"What is the longest holiday break in {name} in {y}?",
                    f"The longest break is {(longest[1] - longest[0]).days + 1} days in a row, from {longest[0].strftime('%-d %B')} to {longest[1].strftime('%-d %B %Y')}."))
    if has_isl:
        faq.append((f"Are the Eid holiday dates in {name} for {y} final?",
                    "Not yet. Eid and other Islamic holidays depend on the moon sighting, so the official dates are confirmed shortly before each holiday and may differ from the estimate by a day."))
    faq_html = "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)

    same_region = [c for c in COUNTRIES if c[3] == region and c[0] != code]
    shown = same_region[:8]
    # Countries past the first 8 of a region were linked only from the index page.
    # Each page also links the next 3 countries in its region, so every country gets links.
    order = [c for c in COUNTRIES if c[3] == region]
    i = next(k for k, c in enumerate(order) if c[0] == code)
    for k in range(1, 4):
        c = order[(i + k) % len(order)]
        if c[0] != code and c not in shown:
            shown.append(c)
    rel = "".join(f'<li><a href="{country_url(c[1], y)}">{flag(c[0])} {esc(c[2])} holidays {y}</a></li>' for c in shown)

    ics = [{"s": g["start"].isoformat(), "e": g["end"].isoformat(), "n": g["base"]} for g in groups]
    ld = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": b.SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Public holidays", "item": b.SITE + "/holidays/"},
            {"@type": "ListItem", "position": 3, "name": f"{name} {y}", "item": b.SITE + path}]
    }, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]

    # Titles use the searcher's own words and stay within 60 characters (SEO playbook)
    sname = {"uae": "UAE", "uk": "UK", "usa": "US"}.get(slug, name)
    kind = {"uk": "Bank Holidays", "usa": "Federal Holidays"}.get(slug, "Public Holidays")
    title = f"{sname} {kind} {y}: Dates & Long Weekends"
    # Kept under 160 characters so Google shows it whole (SEO audit, 30 Dec 2026)
    meta = (f"All {len(groups)} public holidays in {name} for {y} with dates, days of the week, "
            f"long weekends and bridge days. Add them to your calendar free.")
    body = f"""<main class="wrap">
<div class="crumbs"><a href="/">Home</a> › <a href="/holidays/">Public holidays</a> › {esc(name)} {y}</div>
<div class="tool-head"><span class="tool-ic" style="font-size:28px">{flag(code)}</span><h1>{esc(name)} Public Holidays {y}</h1>
<p>Every official holiday in {esc(name)} for {y}, with long weekends and a live countdown.</p></div>
<div class="layout"><div>
<div class="panel" id="tool">
<div class="result" id="next"></div>
<div class="scroll" style="margin-top:16px"><table class="tbl hol"><thead><tr><th>Holiday</th><th>Date ({y})</th><th>Days off</th><th>Countdown</th></tr></thead><tbody id="rows">{rows}</tbody></table></div>
<div class="btns" style="margin-top:16px"><button class="btn" id="ics">Add all to my calendar (.ics)</button><button class="btn ghost" id="print">Print list</button></div>
</div>
<div class="qa"><p class="qa-q">How many public holidays does {esc(name)} have in {y}?</p><p>{intro}</p><p class="qa-d">Dates checked {b.LASTMOD_LONG}.</p></div>
{b.ad("tool_below")}
<section class="content"><article>
<h2>{esc(name)} holidays {y} at a glance</h2>
{notes_html}
<h2>Long weekends and breaks in {y}</h2>
<ul>{runs_li}</ul>
{('<h2>Bridge days: turn 1 day of leave into a long break</h2><ul>' + bridge_li + '</ul>') if bridge_li else ''}
<h2>{y} compared with {y - 1}</h2>
<ul>{cmp_li}</ul>
{'<p>Some countries and employers give a replacement day when a holiday falls on a weekend; check your contract or the official announcement.</p>' if moved else ''}
{reg_html}
<h2>Holidays by month</h2>
<ul>{month_li}</ul>
<h2>Frequently asked questions</h2>
{faq_html}
<p class="note">Last updated {b.LASTMOD}. Dates come from official government calendars as compiled by the open-source <a href="https://github.com/vacanza/holidays" rel="nofollow noopener">python-holidays</a> project. Always confirm with your employer or the official government announcement before booking travel.</p>
</article></section>
</div>
<aside class="sidebar">
<div class="panel"><h3>More in {esc(region)}</h3><ul class="side-links">{rel}</ul></div>
{b.ad("sidebar", "side")}
<div class="panel" style="margin-top:16px"><h3>Plan your days</h3><ul class="side-links">
<li><a href="/date-difference-calculator/">Days between dates</a></li><li><a href="/time-card-calculator/">Time card calculator</a></li>
{money_links(code)}<li><a href="/holidays/">All countries →</a></li></ul></div>
</aside></div></main>
<script>
(function(){{
var H={json.dumps(ics)},C={json.dumps(name)},Y={y};
var today=new Date();today.setHours(0,0,0,0);
function d(s){{var p=s.split('-');return new Date(+p[0],p[1]-1,+p[2]);}}
var next=null;
document.querySelectorAll('#rows tr').forEach(function(tr){{
  var s=d(tr.dataset.start),e=d(tr.dataset.end),c=tr.querySelector('.cd'),n=Math.round((s-today)/864e5);
  if(e<today){{c.textContent='Passed';tr.style.opacity=.55;}}
  else if(s<=today){{c.textContent='Today';if(!next)next=tr;}}
  else{{c.textContent=n+(n==1?' day':' days');if(!next)next=tr;}}
}});
var el=document.getElementById('next');
if(next){{var s=d(next.dataset.start),n=Math.round((s-today)/864e5);
  el.innerHTML='<div class="note">Next public holiday in '+C+'</div><div class="big">'+(n<=0?'Today':n+(n==1?' day':' days'))+'</div><div>'+next.cells[0].querySelector('b').textContent+' — '+next.cells[1].textContent+'</div>';
  next.style.background='var(--lime-soft)';}}
else el.innerHTML='<div class="note">All '+Y+' holidays in '+C+' have passed.</div>';
document.getElementById('print').onclick=function(){{window.print();}};
document.getElementById('ics').onclick=function(){{
  var L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Toolboxar//Holidays//EN','CALSCALE:GREGORIAN'];
  H.forEach(function(h,i){{var e=d(h.e);e.setDate(e.getDate()+1);
    var f=function(x){{return x.getFullYear()+String(x.getMonth()+1).padStart(2,'0')+String(x.getDate()).padStart(2,'0');}};
    L.push('BEGIN:VEVENT','UID:'+Y+'-'+i+'@toolboxar.com','DTSTAMP:'+f(new Date())+'T000000Z','DTSTART;VALUE=DATE:'+h.s.replace(/-/g,''),'DTEND;VALUE=DATE:'+f(e),'SUMMARY:'+h.n+' ('+C+')','TRANSP:TRANSPARENT','END:VEVENT');}});
  L.push('END:VCALENDAR');
  TBX.download(new Blob([L.join('\\r\\n')],{{type:'text/calendar'}}),C.replace(/\\W+/g,'-').toLowerCase()+'-holidays-'+Y+'.ics');
}};
}})();
</script>
"""
    b.write(path, b.head(title, meta, path, ld) + body + b.footer())
    return path

def build_hub(b, pages):
    y = YEARS[0]
    sections = ""
    for r in REGIONS:
        cards = ""
        for code, slug, name, region, kw, note in COUNTRIES:
            if region != r:
                continue
            groups = pages[(code, y)][3]
            nxt = json.dumps([g["start"].isoformat() for g in groups])
            cards += (f'<a class="card" href="{country_url(slug, y)}" data-tool="{esc(name.lower())} {code.lower()} holidays" data-dates=\'{nxt}\'>'
                      f'<span class="ic" style="font-size:26px">{flag(code)}</span><h3>{esc(name)}</h3>'
                      f'<p>{len(groups)} public holidays in {y}<span class="nx"></span></p></a>')
        sections += f'<section data-group="{esc(r)}"><div class="section-title"><h2>{esc(r)}</h2></div><div class="grid">{cards}</div></section>'
    path = "/holidays/"
    title = f"Public Holidays {y} by Country: Dates & Long Weekends"
    meta = f"Public holidays for {y} in {len(COUNTRIES)} countries including Saudi Arabia, UAE, Pakistan, India, the US and UK. See dates, long weekends and bridge days."
    body = f"""<main class="wrap">
<div class="crumbs"><a href="/">Home</a> › Public holidays</div>
<div class="tool-head"><span class="tool-ic">{svg("calendar", 26)}</span><h1>Public Holidays {y}</h1>
<p>Official holiday dates, long weekends and bridge days for {len(COUNTRIES)} countries.</p></div>
<div class="search" style="max-width:560px;margin:0 0 24px"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
<input id="q" type="search" placeholder="Find a country — e.g. Saudi Arabia, India, UK" autocomplete="off" aria-label="Find a country"></div>
{b.ad("cat_top")}
{sections}
<section class="content"><article>
<h2>How to use these holiday calendars</h2>
<p>Pick your country to see every public holiday in {y} with its date and day of the week, how many days are left until each one, and which holidays join up with the weekend to make a long break. Each page also lists <b>bridge days</b>: single working days that sit between a holiday and the weekend. Taking just one day of leave on a bridge day can turn a holiday into a four- or five-day break.</p>
<p>You can add a country's full holiday list to Google Calendar, Outlook or Apple Calendar with one click using the <b>Add to my calendar</b> button. Islamic holidays such as Eid al-Fitr and Eid al-Adha are shown with their expected dates, which may move by a day once the moon is sighted.</p>
<p>To count the days or working days until a holiday, use the <a href="/date-difference-calculator/">date difference calculator</a>. Travelling over a long weekend? The <a href="/currency-converter/">currency converter</a> shows today's rate for 149 currencies, and the <a href="/tip-calculator/">tip calculator</a> splits restaurant bills.</p>
</article></section>
</main>
<script>
(function(){{var t=new Date();t.setHours(0,0,0,0);
document.querySelectorAll('.card[data-dates]').forEach(function(c){{var ds=JSON.parse(c.dataset.dates);
 for(var i=0;i<ds.length;i++){{var p=ds[i].split('-'),d=new Date(+p[0],p[1]-1,+p[2]);if(d>=t){{var n=Math.round((d-t)/864e5);c.querySelector('.nx').textContent=' · next in '+n+(n==1?' day':' days');break;}}}}}});
}})();
</script>
"""
    b.write(path, b.head(title, meta, path) + body + b.footer())
