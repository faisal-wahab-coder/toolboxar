"""Currency pair pages: /currency/<from>-to-<to>/ for 7 currencies (42 pages).
Rates: fawazahmed0 exchange-api daily snapshots (see currency_data.py), fetched at build time.
Each page carries its own numbers: today's rate, a 30-day chart, high/low/average,
amount tables both ways, worked examples and pair-specific notes.
"""
import json, html, datetime
import currency_data as cd
from icons import svg

esc = html.escape

# Hand-written, stable facts about each currency (no rates here: rates come from the data).
CUR = {
    "usd": dict(name="US Dollar", plural="US dollars", sym="$", sub="100 cents", bank="Federal Reserve",
                where="the United States (also used in Ecuador, El Salvador, Panama and several other places)",
                regime="floats freely. It is the world's main reserve currency, and most other exchange rates are quoted against it.",
                group="west", peg=None),
    "eur": dict(name="Euro", plural="euros", sym="€", sub="100 cents", bank="European Central Bank",
                where="the euro area, the group of European Union countries that share the euro",
                regime="floats freely. Its value is set by trading in global currency markets, and the European Central Bank sets interest rates for the whole euro area.",
                group="west", peg=None),
    "gbp": dict(name="British Pound", plural="British pounds", sym="£", sub="100 pence", bank="Bank of England",
                where="the United Kingdom",
                regime="floats freely. Bank of England interest-rate decisions and UK economic data are the usual reasons it moves.",
                group="west", peg=None),
    "sar": dict(name="Saudi Riyal", plural="Saudi riyals", sym="SR", sub="100 halalas", bank="Saudi Central Bank (SAMA)",
                where="Saudi Arabia",
                regime="is pegged to the US dollar at 3.75 riyals per dollar, a rate held since 1986. Against other currencies it rises and falls with the dollar.",
                group="gulf", peg=3.75),
    "aed": dict(name="UAE Dirham", plural="UAE dirhams", sym="Dh", sub="100 fils", bank="Central Bank of the UAE",
                where="the United Arab Emirates",
                regime="is pegged to the US dollar at 3.6725 dirhams per dollar, a rate held since 1997. Against other currencies it rises and falls with the dollar.",
                group="gulf", peg=3.6725),
    "pkr": dict(name="Pakistani Rupee", plural="Pakistani rupees", sym="Rs", sub="100 paisa", bank="State Bank of Pakistan",
                where="Pakistan",
                regime="has a market-based exchange rate: banks and exchange companies set it through trading, and the State Bank of Pakistan can step in to calm sharp swings.",
                group="sasia", peg=None),
    "inr": dict(name="Indian Rupee", plural="Indian rupees", sym="₹", sub="100 paise", bank="Reserve Bank of India",
                where="India",
                regime="is a managed float: the market sets the rate, and the Reserve Bank of India buys or sells dollars to smooth out large moves.",
                group="sasia", peg=None),
}
ORDER = ["usd", "eur", "gbp", "sar", "aed", "pkr", "inr"]
PAIRS = [(a, b) for a in ORDER for b in ORDER if a != b]

# Who converts in each direction, by currency group.
WHO = {
    ("gulf", "sasia"): "This is one of the world's busiest remittance routes. Millions of workers in {fc} send part of their wages home to families in {tc}, so most people checking {A} to {B} want to know how many {tp} a transfer will deliver.",
    ("west", "sasia"): "People in {fc} sending money to family in {tc}, paying for property or school fees back home, or planning a trip are the usual reasons to convert {A} to {B}.",
    ("sasia", "gulf"): "Travellers, Umrah and Hajj pilgrims, job seekers moving to the Gulf and families budgeting a visit all need to know what their {fp} are worth in {tp}.",
    ("sasia", "west"): "Students paying tuition abroad, travellers buying foreign cash, importers paying invoices and families supporting relatives in {tc} convert {A} to {B}.",
    ("gulf", "gulf"): "Both currencies are pegged to the US dollar, so the {A}/{B} rate hardly moves. People driving or flying between the two countries, and businesses trading across the border, use it mainly to check that a money changer's price is fair.",
    ("west", "gulf"): "Tourists, expats starting a job in {tc}, and pilgrims travelling for Umrah or Hajj convert {A} to {B}.",
    ("gulf", "west"): "Expats sending savings home, paying bills or tuition in {tc}, or planning a holiday convert {A} to {B}.",
    ("west", "west"): "Travellers, online shoppers, freelancers invoicing foreign clients and investors are the main users of the {A}/{B} rate, one of the most traded pairs in the world.",
    ("sasia", "sasia"): "Official trade and travel between the two countries are limited, so few banks quote {A} to {B} directly. Money changers usually price it through the US dollar, which is how the rate on this page is calculated too.",
}
COUNTRY = {"usd": "the US", "eur": "the euro area", "gbp": "the UK", "sar": "Saudi Arabia", "aed": "the UAE",
           "pkr": "Pakistan", "inr": "India"}

def fmt_rate(x):
    if x >= 100: return f"{x:,.2f}"
    if x >= 1: return f"{x:,.4f}"
    if x >= 0.01: return f"{x:.5f}"
    return f"{x:.7f}"

def fmt_amt(x):
    return f"{x:,.2f}"

def amounts_for(rate):
    """Sensible amounts to tabulate for a 'from' currency, given units of 'to' per 1 'from'."""
    if rate < 0.05:
        return [100, 500, 1000, 2000, 5000, 10000, 25000, 50000, 100000, 500000]
    return [1, 5, 10, 25, 50, 100, 250, 500, 1000, 5000, 10000]

def pair_url(a, b):
    return f"/currency/{a}-to-{b}/"

def default_amount(a, b, rate):
    if CUR[a]["group"] == "sasia" and rate < 0.05:
        return 10000
    if (CUR[a]["group"], CUR[b]["group"]) in (("gulf", "sasia"), ("west", "sasia")):
        return 1000
    return 100

def series(history, a, b):
    return [(s["date"], cd.cross(s["rates"], a, b)) for s in history]

def chart_svg(pts, A, B):
    """Inline SVG line chart (no JS) of the last 30 days."""
    W, H, L, R, T, Bm = 640, 220, 64, 12, 14, 28
    vals = [v for _, v in pts]
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * 0.12 or hi * 0.002 or 0.001
    lo2, hi2 = lo - pad, hi + pad
    n = len(pts)
    X = lambda i: L + (W - L - R) * i / max(1, n - 1)
    Y = lambda v: T + (H - T - Bm) * (1 - (v - lo2) / (hi2 - lo2))
    line = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, (_, v) in enumerate(pts))
    area = f"{X(0):.1f},{H - Bm} " + line + f" {X(n - 1):.1f},{H - Bm}"
    grid = ""
    for k in range(3):
        v = lo2 + (hi2 - lo2) * (k + 0.5) / 3
        grid += (f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="currentColor" stroke-opacity=".12"/>'
                 f'<text x="{L - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" font-size="12" fill="currentColor" fill-opacity=".65">{fmt_rate(v)}</text>')
    d0 = datetime.date.fromisoformat(pts[0][0]).strftime("%-d %b")
    d1 = datetime.date.fromisoformat(pts[-1][0]).strftime("%-d %b")
    return (f'<svg class="fx-chart" viewBox="0 0 {W} {H}" role="img" aria-label="{A} to {B} exchange rate, last 30 days">'
            f'{grid}<polygon points="{area}" fill="#a3e635" fill-opacity=".14"/>'
            f'<polyline points="{line}" fill="none" stroke="#a3e635" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<circle cx="{X(n - 1):.1f}" cy="{Y(vals[-1]):.1f}" r="4" fill="#a3e635"/>'
            f'<text x="{L}" y="{H - 8}" font-size="12" fill="currentColor" fill-opacity=".65">{d0}</text>'
            f'<text x="{W - R}" y="{H - 8}" text-anchor="end" font-size="12" fill="currentColor" fill-opacity=".65">{d1}</text></svg>')

def peg_note(a, b, rate):
    pa, pb = CUR[a]["peg"], CUR[b]["peg"]
    A, B = a.upper(), b.upper()
    if pa and pb:
        return (f"Because both the {CUR[a]['name']} and the {CUR[b]['name']} are pegged to the US dollar "
                f"({pa} {A} and {pb} {B} per dollar), the rate is effectively fixed at {pb} ÷ {pa} = <b>{fmt_rate(pb / pa)} {B}</b> per {A}. "
                f"Any difference you see at a counter is the changer's margin, not a market move.")
    if pa and b == "usd":
        return f"The {CUR[a]['name']} is pegged to the dollar, so 1 {A} is always about 1 ÷ {pa} = <b>{fmt_rate(1 / pa)} USD</b>."
    if pb and a == "usd":
        return f"The {CUR[b]['name']} is pegged to the dollar, so 1 USD is always about <b>{pb} {B}</b>."
    if pa:
        return (f"Because the {CUR[a]['name']} is pegged to the US dollar, {A} to {B} moves almost exactly like USD to {B}: "
                f"when the dollar strengthens against the {CUR[b]['name']}, so does the {CUR[a]['name']}.")
    if pb:
        return (f"Because the {CUR[b]['name']} is pegged to the US dollar, {A} to {B} moves almost exactly like {A} to USD: "
                f"a stronger dollar means fewer {CUR[b]['plural']} for each {A}.")
    return ""

def build(b):
    """b = build module. Returns list of URLs built."""
    latest, history, names = cd.load()
    rates, day = latest["rates"], latest["date"]
    dayd = datetime.date.fromisoformat(day)
    day_h = dayd.strftime("%-d %B %Y")
    cd.refresh_long(dayd)
    longs = cd.load_long(dayd)
    urls = []
    for a, c in PAIRS:
        urls.append(build_pair(b, a, c, rates, history, day_h, longs))
    return urls

def build_pair(b, a, c, rates, history, day_h, longs=None):
    A, B = a.upper(), c.upper()
    fa, fc = CUR[a], CUR[c]
    r = cd.cross(rates, a, c)
    inv = 1 / r
    pts = series(history, a, c)
    vals = [v for _, v in pts]
    hi_i = max(range(len(vals)), key=lambda i: vals[i])
    lo_i = min(range(len(vals)), key=lambda i: vals[i])
    avg = sum(vals) / len(vals)
    chg = (vals[-1] / vals[0] - 1) * 100
    d = lambda i: datetime.date.fromisoformat(pts[i][0]).strftime("%-d %b")
    first_day = datetime.date.fromisoformat(pts[0][0]).strftime("%-d %B")
    amt = default_amount(a, c, r)
    fixed = bool(fa["peg"] and fc["peg"]) or (fa["peg"] and c == "usd") or (fc["peg"] and a == "usd")
    if abs(chg) < 0.05:
        trend = f"was essentially unchanged over the last 30 days ({chg:+.2f}%)"
    elif chg > 0:
        trend = f"rose {chg:.2f}% over the last 30 days, so the {fa['name']} buys more {fc['plural']} than it did on {first_day}"
    else:
        trend = f"fell {abs(chg):.2f}% over the last 30 days, so the {fa['name']} buys fewer {fc['plural']} than it did on {first_day}"

    if max(vals) - min(vals) < 1e-9 * max(vals):
        range_txt = f"It held at {fmt_rate(r)} on every day of the period."
    else:
        range_txt = f"Over the period it ranged from {fmt_rate(vals[lo_i])} ({d(lo_i)}) to {fmt_rate(vals[hi_i])} ({d(hi_i)}), averaging {fmt_rate(avg)}."
    # amount tables
    def table(x, y, rate):
        rows = "".join(f"<tr><td>{fmt_amt(n).replace('.00', '')} {x.upper()}</td><td>{fmt_amt(n * rate)} {y.upper()}</td></tr>"
                       for n in amounts_for(rate))
        return (f'<table class="tbl"><thead><tr><th>{CUR[x]["name"]} ({x.upper()})</th><th>{CUR[y]["name"]} ({y.upper()})</th></tr></thead>'
                f'<tbody>{rows}</tbody></table>')

    # worked example: a provider margin of 1.5% plus a flat fee
    ex_amt = amt
    margin = 0.015
    fee = {"usd": 5, "eur": 5, "gbp": 4, "sar": 20, "aed": 20, "pkr": 1000, "inr": 400}[a]
    mid_out = ex_amt * r
    prov_rate = r * (1 - margin)
    prov_out = (ex_amt - fee) * prov_rate
    lost = mid_out - prov_out
    lost_pct = lost / mid_out * 100

    # ---- the past year (unique to each pair) ----
    year_html = ""
    rows_y = []
    for ago in sorted((longs or {}), reverse=True):
        sn = longs[ago]
        if a in sn["rates"] and c in sn["rates"]:
            ry = cd.cross(sn["rates"], a, c)
            rows_y.append((datetime.date.fromisoformat(sn["date"]), ry, (r / ry - 1) * 100))
    if rows_y:
        trs = "".join(f"<tr><td>{dd.strftime('%-d %b %Y')}</td><td>{fmt_rate(ry)} {B}</td><td>{amt_ch:+.2f}%</td></tr>" for dd, ry, amt_ch in rows_y)
        trs += f"<tr><td><b>{day_h}</b></td><td><b>{fmt_rate(r)} {B}</b></td><td>–</td></tr>"
        d0, r0, p0 = rows_y[0]
        if fixed or abs(p0) < 0.05:
            yr_txt = f"Over the past year the rate barely moved: 1 {A} was {fmt_rate(r0)} {B} on {d0.strftime('%-d %B %Y')} and is {fmt_rate(r)} {B} now."
        else:
            more = "more" if p0 > 0 else "fewer"
            yr_txt = (f"Since {d0.strftime('%-d %B %Y')}, when 1 {A} was {fmt_rate(r0)} {B}, the {fa['name']} has "
                      f"{'gained' if p0 > 0 else 'lost'} {abs(p0):.2f}% against the {fc['name']}. "
                      f"{fmt_amt(amt).replace('.00', '')} {A} now buys {fmt_amt(abs(amt * r - amt * r0))} {more} {fc['plural']} than it did then.")
        year_html = (f"<h2>{A} to {B} over the past year</h2><p>{yr_txt}</p>"
                     f'<table class="tbl"><thead><tr><th>Date</th><th>1 {A} =</th><th>Change to today</th></tr></thead><tbody>{trs}</tbody></table>')

    grp = (fa["group"], fc["group"])
    who = WHO[grp].format(A=A, B=B, fp=fa["plural"], tp=fc["plural"], fc=COUNTRY[a], tc=COUNTRY[c])
    peg = peg_note(a, c, r)
    usd_note = ""
    if "usd" not in (a, c):
        usd_note = (f"<p>There is no single global market for {A}/{B}, so the rate is worked out through the US dollar. "
                    f"On {day_h}, 1 USD = {fmt_rate(rates[a])} {A} and 1 USD = {fmt_rate(rates[c])} {B}, so "
                    f"1 {A} = {fmt_rate(rates[c])} ÷ {fmt_rate(rates[a])} = <b>{fmt_rate(r)} {B}</b>. Banks and transfer apps do the same sum, then add their margin.</p>")
    else:
        usd_note = (f"<p>The figure above is the mid-market rate: the midpoint between the prices at which banks buy and sell {A} and {B} on the wholesale market. "
                    f"It is the fairest benchmark, but it is not the rate a bank or exchange counter will give you; they add a margin on top.</p>")

    tips_extra = {
        ("gulf", "sasia"): "<li><b>Compare exchange houses and apps on the same day.</b> On this route the gap between the best and worst offer is often larger than the fee, so the number to compare is how many " + fc["plural"] + " arrive, not the fee alone.</li><li><b>Use a licensed bank, exchange house or app.</b> Regulated channels keep your transfer legal and traceable. Informal hundi or hawala transfers give you no protection if the money goes missing and are illegal in many countries.</li>",
        ("west", "sasia"): "<li><b>Avoid sending through your high-street bank by default.</b> Specialist transfer services usually quote a rate closer to the mid-market figure.</li>",
        ("sasia", "gulf"): "<li><b>Buy some riyals or dirhams before you fly,</b> but compare a few licensed money changers first. Airport counters often have the widest margins.</li>",
        ("sasia", "west"): "<li><b>For tuition, ask the university about approved payment partners.</b> They often offer better rates than a standard bank wire.</li>",
        ("gulf", "gulf"): "<li><b>You should get very close to " + fmt_rate(r) + " " + B + " per " + A + ".</b> A quote far from that is a margin you can shop around to avoid.</li>",
        ("west", "gulf"): "<li><b>Cards are widely accepted in " + COUNTRY[c] + ".</b> If you pay by card, always choose to be charged in " + B + ", not " + A + ".</li>",
        ("gulf", "west"): "<li><b>Send larger amounts less often.</b> Flat fees hurt small transfers most.</li>",
        ("west", "west"): "<li><b>Use a card with no foreign transaction fee when travelling,</b> and decline dynamic currency conversion at the till.</li>",
        ("sasia", "sasia"): "<li><b>Expect a wider spread than on dollar pairs,</b> because the dealer has to convert twice.</li>",
    }[grp]

    faq = [
        (f"How much is {fmt_amt(amt).replace('.00', '')} {A} in {B} today?",
         f"At the mid-market rate on {day_h}, {fmt_amt(amt).replace('.00', '')} {A} = {fmt_amt(amt * r)} {B}. A bank or transfer service will give you slightly less after its margin and fees."),
        (f"Did the {A} get stronger or weaker against the {B} in the last 30 days?",
         f"The {A} to {B} rate {trend.split(', so')[0]}. Its 30-day high was {fmt_rate(vals[hi_i])} on {d(hi_i)} and its low was {fmt_rate(vals[lo_i])} on {d(lo_i)}." if not fixed else
         f"Neither, in practice. The rate stayed close to {fmt_rate(r)} because of the dollar peg; the 30-day range was {fmt_rate(min(vals))} to {fmt_rate(max(vals))}."),
        (f"Why is my bank's {A} to {B} rate different from this one?",
         f"This page shows the mid-market reference rate. Banks, exchange houses and apps add a margin (often 0.5% to 3%) and sometimes a fixed fee. Compare offers by the final amount of {B} you receive."),
        (f"How do I convert {B} back to {A}?",
         f"Divide by the rate, or multiply by the inverse: 1 {B} = {fmt_rate(inv)} {A}. You can also open the {B} to {A} page for a ready-made table."),
        ("How often are these rates updated?",
         "The rates are daily reference rates from the free, open-source exchange-api project. This page was built with the rate for " + day_h + ", and it is rebuilt regularly. For a live dealing rate, check with your bank or transfer provider."),
    ]
    faq_html = "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(x)}</p></details>' for q, x in faq)

    path = pair_url(a, c)
    rev = pair_url(c, a)
    rel_li = "".join(f'<li><a href="{pair_url(a, z)}">{A} to {z.upper()}</a></li>' for z in ORDER if z not in (a, c))
    to_li = "".join(f'<li><a href="{pair_url(z, c)}">{z.upper()} to {B}</a></li>' for z in ORDER if z not in (a, c))

    title = f"{A} to {B}: {fa['name']} to {fc['name']} Rate Today | Toolboxar"
    meta = (f"1 {A} = {fmt_rate(r)} {B} ({day_h}). Convert {fa['plural']} to {fc['plural']} with a free calculator, "
            f"30-day chart, high and low, and ready-made amount tables.")
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": b.SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Currency converter", "item": b.SITE + "/currency-converter/"},
              {"@type": "ListItem", "position": 3, "name": f"{A} to {B}", "item": b.SITE + path}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]}]

    body = f"""<main class="wrap">
<div class="crumbs"><a href="/">Home</a> › <a href="/currency-converter/">Currency converter</a> › {A} to {B}</div>
<div class="tool-head"><span class="tool-ic">{svg("exchange", 26)}</span><h1>{A} to {B}: {esc(fa['name'])} to {esc(fc['name'])}</h1>
<p>Convert {esc(fa['plural'])} to {esc(fc['plural'])} at the mid-market rate for {day_h}, with a 30-day chart and amount tables.</p></div>
<div class="layout"><div>
<div class="panel" id="tool">
<div class="fields"><div class="field"><label for="amt">Amount in {A}</label><input id="amt" type="number" value="{amt}" min="0" step="any" inputmode="decimal"></div>
<div class="field"><label>Other direction</label><a class="btn ghost" href="{rev}" style="width:100%;justify-content:center">{B} to {A} instead ⇄</a></div></div>
<div class="result" id="out" aria-live="polite"><div class="note">{fmt_amt(amt).replace('.00', '')} {A} =</div><div class="big">{fmt_amt(amt * r)} {B}</div>
<div>1 {A} = {fmt_rate(r)} {B} · 1 {B} = {fmt_rate(inv)} {A}</div></div>
<div class="stats">
<div class="stat"><b>{fmt_rate(vals[hi_i])}</b><span>30-day high ({d(hi_i)})</span></div>
<div class="stat"><b>{fmt_rate(vals[lo_i])}</b><span>30-day low ({d(lo_i)})</span></div>
<div class="stat"><b>{fmt_rate(avg)}</b><span>30-day average</span></div>
<div class="stat"><b>{chg:+.2f}%</b><span>30-day change</span></div>
</div>
<h3 style="margin:22px 0 6px">{A} to {B}, last 30 days</h3>
{chart_svg(pts, A, B)}
<p class="note" style="margin:8px 0 0">Mid-market reference rates, {first_day} – {day_h}. Not a live dealing rate.</p>
</div>
{b.ad("tool_below")}
<section class="content"><article>
<h2>{A} to {B} today</h2>
<p>On {day_h}, <b>1 {fa['name']} = {fmt_rate(r)} {fc['plural']}</b>, and 1 {fc['name']} = {fmt_rate(inv)} {fa['plural']}. The rate {trend}. {range_txt}</p>
{('<p>' + peg + '</p>') if peg else ''}
{year_html}
<h2>{fa['name']} to {fc['name']} conversion table</h2>
<div class="fx-tables"><div class="scroll" style="max-height:none">{table(a, c, r)}</div><div class="scroll" style="max-height:none">{table(c, a, inv)}</div></div>
<h2>Who converts {A} to {B}</h2>
<p>{who}</p>
<h2>How the {A} to {B} rate is worked out</h2>
{usd_note}
<h2>How much you really get: a worked example</h2>
<p>Say you change <b>{fmt_amt(ex_amt).replace('.00', '')} {A}</b>. At the mid-market rate that is worth {fmt_amt(mid_out)} {B}. A typical provider might charge a {fee} {A} fee and offer a rate 1.5% below mid-market, {fmt_rate(prov_rate)} instead of {fmt_rate(r)}. You would then receive ({fmt_amt(ex_amt).replace('.00', '')} − {fee}) × {fmt_rate(prov_rate)} = <b>{fmt_amt(prov_out)} {B}</b>, which is {fmt_amt(lost)} {B} ({lost_pct:.1f}%) less than the headline figure. That hidden cost is why you should compare the final amount, not just the advertised fee.</p>
<h2>Tips for a better {A} to {B} rate</h2>
<ul>
<li><b>Know the mid-market rate before you shop.</b> Use the calculator above as your benchmark and work out each quote's margin: (mid-market rate − offered rate) ÷ mid-market rate.</li>
{tips_extra}
<li><b>Watch for "zero fee" offers.</b> They usually make their money through a weaker exchange rate.</li>
<li><b>Pay in the local currency.</b> When a card terminal or website offers to charge you in your home currency, decline it; that conversion is almost always worse.</li>
</ul>
<h2>About the {fa['name']} ({A})</h2>
<p>The {fa['name']} ({fa['sym']}, divided into {fa['sub']}) is the currency of {fa['where']}. It is issued by the {fa['bank']} and {fa['regime']}</p>
<h2>About the {fc['name']} ({B})</h2>
<p>The {fc['name']} ({fc['sym']}, divided into {fc['sub']}) is the currency of {fc['where']}. It is issued by the {fc['bank']} and {fc['regime']}</p>
<h2>Frequently asked questions</h2>
{faq_html}
<p class="note">Rates for {day_h} from the open-source <a href="https://github.com/fawazahmed0/exchange-api" rel="nofollow noopener">exchange-api</a> project (daily reference rates compiled from public sources). They are for information only, are not an offer to buy or sell currency, and may differ from the rate your bank or provider gives you. This is not financial advice.</p>
</article></section>
</div>
<aside class="sidebar">
<div class="panel"><h3>Convert {A} to other currencies</h3><ul class="side-links">{rel_li}</ul></div>
{b.ad("sidebar", "side")}
<div class="panel" style="margin-top:16px"><h3>Convert to {B}</h3><ul class="side-links">{to_li}</ul></div>
<div class="panel" style="margin-top:16px"><h3>More tools</h3><ul class="side-links">
<li><a href="/currency-converter/">Currency converter (149 currencies)</a></li><li><a href="/percentage-calculator/">Percentage calculator</a></li>
<li><a href="/salary-to-hourly-calculator/">Salary to hourly</a></li><li><a href="/compound-interest-calculator/">Compound interest</a></li></ul></div>
</aside></div></main>
<script>
(function(){{var R={r!r},A="{A}",B="{B}";
function f(n){{return n.toLocaleString('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}})}}
function calc(){{var v=TBX.num('amt');TBX.$('out').innerHTML='<div class="note">'+f(v).replace(/\\.00$/,'')+' '+A+' =</div><div class="big">'+f(v*R)+' '+B+'</div><div>1 '+A+' = {fmt_rate(r)} '+B+' · 1 '+B+' = {fmt_rate(inv)} '+A+'</div>';}}
TBX.$('amt').addEventListener('input',calc);
}})();
</script>
"""
    b.write(path, b.head(title, meta, path, ld) + body + b.footer())
    return path
