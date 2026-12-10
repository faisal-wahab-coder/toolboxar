"""Currency converter (149 currencies). Rates are a daily snapshot taken at build time
from the fawazahmed0 exchange-api (see currency_data.py); visitors never call the API."""
import json, datetime
import currency_data as cd
from currency_pages import CUR, ORDER, pair_url, fmt_rate, fmt_amt

cd.refresh(verbose=True)
_latest, _hist, _names = cd.load()
R = _latest["rates"]
DAY = datetime.date.fromisoformat(_latest["date"]).strftime("%-d %B %Y")
POPULAR = ["usd", "eur", "gbp", "sar", "aed", "pkr", "inr", "cad", "aud", "jpy", "cny", "chf", "qar", "kwd",
           "omr", "bhd", "egp", "try", "bdt", "php", "ngn", "zar", "mxn", "brl", "sgd", "myr", "idr", "krw"]
POPULAR = [c for c in POPULAR if c in R]
REST = sorted((c for c in R if c not in POPULAR), key=lambda c: _names.get(c, c))
NAMES = {c: _names.get(c, c.upper()) for c in R}
for c, v in CUR.items():
    NAMES[c] = v["name"]

def _opts(sel):
    o = '<optgroup label="Popular">' + "".join(
        f'<option value="{c}"{" selected" if c == sel else ""}>{c.upper()} – {NAMES[c]}</option>' for c in POPULAR) + "</optgroup>"
    o += '<optgroup label="All currencies">' + "".join(
        f'<option value="{c}"{" selected" if c == sel else ""}>{c.upper()} – {NAMES[c]}</option>' for c in REST) + "</optgroup>"
    return o

# worked example numbers (default: 100 USD -> EUR) and a cross-rate example (1,000 SAR -> PKR)
_ex = 100 * R["eur"]
_sp = R["pkr"] / R["sar"]
_compact = {c: float(f"{v:.8g}") for c, v in R.items()}

_pairs_html = "".join(
    f'<a class="chip" href="{pair_url(a, b)}">{a.upper()} → {b.upper()}</a>' for a in ORDER for b in ORDER if a != b)

TOOLS = [{
    "slug": "currency-converter", "cat": "finance",
    "name": "Currency Converter",
    "short": "Convert between 149 currencies at the daily mid-market rate.",
    "keywords": ["exchange rate", "forex", "money converter", "usd to eur", "sar to pkr", "aed to inr", "fx"],
    "title": "Currency Converter — 149 Currencies at Today's Mid-Market Rate | Toolboxar",
    "meta": f"Free currency converter for 149 currencies, including USD, EUR, GBP, SAR, AED, PKR and INR. Daily mid-market rates ({DAY}), an amount table and no sign-up.",
    "h1": "Currency Converter",
    "sub": "Convert any amount between 149 world currencies at the daily mid-market reference rate.",
    "related": ["percentage-calculator", "salary-to-hourly-calculator", "compound-interest-calculator", "loan-calculator", "unit-converter"],
    "private": True,
    "note": f"Rates for {DAY} from the open-source exchange-api project. Last updated {datetime.date.today().isoformat()}. Rates are for information only and are not an offer to buy or sell currency; your bank or provider will quote its own rate. This is not financial advice.",
    "ui": f"""<div class="fields"><div class="field"><label for="amt">Amount</label><input id="amt" type="number" value="100" min="0" step="any" inputmode="decimal"></div>
<div class="field"><label for="from">From</label><select id="from">{_opts("usd")}</select></div>
<div class="field"><label for="to">To</label><select id="to">{_opts("eur")}</select></div></div>
<div class="btns"><button class="btn" id="go" type="button">Convert</button><button class="btn ghost" id="swap" type="button">⇄ Swap</button><button class="btn ghost" id="copy" type="button">Copy result</button></div>
<div class="result" id="out" aria-live="polite"></div>
<p class="note" style="margin:12px 0 0">Mid-market reference rates for {DAY}. Not a live dealing rate.</p>""",
    "js": f"""
var R={json.dumps(_compact, separators=(',', ':'))},N={json.dumps(NAMES, separators=(',', ':'), ensure_ascii=False)},P={json.dumps({f"{a}-{b}": pair_url(a, b) for a in ORDER for b in ORDER if a != b})};
function fr(x){{if(x>=100)return x.toLocaleString('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}});if(x>=1)return x.toFixed(4);if(x>=0.01)return x.toFixed(5);return x.toPrecision(4)}}
function fa(x){{return x.toLocaleString('en-US',{{minimumFractionDigits:2,maximumFractionDigits:2}})}}
var last='';
function calc(){{
 var v=TBX.num('amt'),a=TBX.$('from').value,b=TBX.$('to').value,r=R[b]/R[a],A=a.toUpperCase(),B=b.toUpperCase();
 var amts=(r<0.05?[100,1000,5000,10000,50000,100000]:[1,10,50,100,500,1000]);
 var rows=amts.map(function(n){{return '<tr><td>'+fa(n).replace(/\\.00$/,'')+' '+A+'</td><td>'+fa(n*r)+' '+B+'</td></tr>'}}).join('');
 last=fa(v).replace(/\\.00$/,'')+' '+A+' = '+fa(v*r)+' '+B;
 var link=P[a+'-'+b]?'<p style="margin:12px 0 0"><a href="'+P[a+'-'+b]+'">'+A+' to '+B+': 30-day chart and history →</a></p>':'';
 TBX.$('out').innerHTML='<div class="note">'+fa(v).replace(/\\.00$/,'')+' '+TBX.esc(N[a])+' =</div><div class="big">'+fa(v*r)+' '+B+'</div>'+
  '<div>1 '+A+' = '+fr(r)+' '+B+' · 1 '+B+' = '+fr(1/r)+' '+A+'</div>'+
  '<div class="scroll"><table class="tbl"><thead><tr><th>'+A+'</th><th>'+B+'</th></tr></thead><tbody>'+rows+'</tbody></table></div>'+link;
}}
(function(){{var q=new URLSearchParams(location.search);['from','to'].forEach(function(k){{var v=(q.get(k)||'').toLowerCase();if(R[v])TBX.$(k).value=v}});if(q.get('amt'))TBX.$('amt').value=q.get('amt');}})();
['amt','from','to'].forEach(function(id){{TBX.$(id).addEventListener('input',calc)}});
TBX.$('go').onclick=calc;
TBX.$('swap').onclick=function(){{var f=TBX.$('from'),t=TBX.$('to'),x=f.value;f.value=t.value;t.value=x;calc()}};
TBX.$('copy').onclick=function(){{if(last)TBX.copy(last)}};
calc();
""",
    "content": f"""
<h2>How to use the currency converter</h2>
<ol>
<li>Type the <b>amount</b> you want to convert.</li>
<li>Choose the currency you have in <b>From</b> and the currency you want in <b>To</b>. The most-used currencies are at the top of each list; all 149 are below them in alphabetical order.</li>
<li>The result updates as you type. Press <b>⇄ Swap</b> to reverse the direction, or <b>Copy result</b> to paste the figure into a message or spreadsheet.</li>
</ol>
<p>Under the result you will see the rate in both directions and a small table of common amounts. For the most-searched pairs, such as US dollars, euros, pounds, Saudi riyals, UAE dirhams, Pakistani rupees and Indian rupees, a link takes you to a page with a 30-day chart, the high and low for the month, and longer conversion tables.</p>

<h2>Where the rates come from</h2>
<p>The converter uses <b>daily mid-market reference rates</b> from the free, open-source <a href="https://github.com/fawazahmed0/exchange-api" rel="nofollow noopener">exchange-api</a> project, which compiles them from public sources. The rates on this page are for <b>{DAY}</b>. They are saved into the page when the site is built, so the converter works instantly, even offline once loaded, and nothing you type is sent anywhere.</p>
<p>The mid-market rate is the midpoint between the price at which banks buy a currency and the price at which they sell it. It is the fairest benchmark for comparing offers, but it is not the rate you will be given at a bank counter, an airport kiosk or in a money-transfer app. Those providers add a margin, and some charge a fixed fee as well.</p>

<h2>How the conversion is calculated</h2>
<p>Every currency is stored as its value against the US dollar. To convert from currency A to currency B, the converter divides B's dollar rate by A's dollar rate:</p>
<p><b>Amount in B = Amount in A × (B per USD ÷ A per USD)</b></p>
<p>For example, on {DAY}, 1 USD = {fmt_rate(R['eur'])} EUR. With the default settings, <b>100 USD = 100 × {fmt_rate(R['eur'])} = {fmt_amt(_ex)} EUR</b>, which is the figure the converter shows when the page loads.</p>
<p>A cross rate works the same way. On the same day, 1 USD = {fmt_rate(R['sar'])} SAR and 1 USD = {fmt_rate(R['pkr'])} PKR, so 1 SAR = {fmt_rate(R['pkr'])} ÷ {fmt_rate(R['sar'])} = <b>{fmt_rate(_sp)} PKR</b>, and 1,000 SAR = {fmt_amt(1000 * _sp)} PKR. Banks and exchange houses price most non-dollar pairs this way, which is why a rate between two smaller currencies often carries a wider spread: the dealer is effectively converting twice.</p>

<h2>Check what a bank or app really charges</h2>
<p>Once you have the mid-market figure, you can work out the hidden margin in any quote:</p>
<p><b>Margin % = (mid-market rate − offered rate) ÷ mid-market rate × 100</b></p>
<p>Suppose you want to send 100 USD to Europe and an app offers 1 USD = {fmt_rate(R['eur'] * 0.98)} EUR with "no fee". The mid-market rate is {fmt_rate(R['eur'])}, so the margin is ({fmt_rate(R['eur'])} − {fmt_rate(R['eur'] * 0.98)}) ÷ {fmt_rate(R['eur'])} = 2.0%. You would receive {fmt_amt(100 * R['eur'] * 0.98)} EUR instead of {fmt_amt(_ex)} EUR. A competitor that charges a 1 USD fee but gives a rate only 0.5% below mid-market would deliver (100 − 1) × {fmt_rate(R['eur'] * 0.995)} = {fmt_amt(99 * R['eur'] * 0.995)} EUR, more than the "free" option. Always compare the final amount that arrives.</p>

<h2>Tips for getting a better exchange rate</h2>
<ul>
<li><b>Avoid airport and hotel exchange counters</b> when you can. They usually have the widest margins.</li>
<li><b>Pay in the local currency abroad.</b> If a card machine asks whether you want to pay in your home currency, say no. That option, called dynamic currency conversion, almost always uses a poor rate.</li>
<li><b>Use a card without foreign transaction fees</b> for travel spending, and withdraw larger amounts less often if your bank charges a flat ATM fee.</li>
<li><b>For family remittances,</b> compare two or three licensed transfer providers on the same day. On routes such as Saudi Arabia or the UAE to Pakistan or India, the difference in the rate is often worth more than the fee.</li>
<li><b>For large transfers</b> such as a house deposit or tuition fees, ask your bank or a specialist broker whether they can improve on their standard rate. Many will for bigger amounts.</li>
</ul>

<h2>Limitations</h2>
<p>Rates on this page are updated once a day, not by the second. Currency markets trade around the clock on weekdays, so the live rate can differ from the reference figure, especially on days with big economic news. Some currencies with official and parallel market rates (for example, where capital controls apply) may trade at very different prices on the street. Use this tool for planning, budgeting and checking quotes, and confirm the final rate with your provider before you send money.</p>

<h2>Popular currency pairs</h2>
<p>Each page below has a 30-day chart, the month's high, low and average, and conversion tables in both directions.</p>
<div class="chips" style="justify-content:flex-start">{_pairs_html}</div>
""",
    "faq": [
        ("How often are the exchange rates updated?",
         f"The rates are daily reference rates. This page currently uses the rates for {DAY}, and the site is rebuilt regularly to pick up new ones. For a live dealing price, check with your bank or transfer provider."),
        ("Is this the rate I will get from my bank?",
         "Probably not. This converter shows the mid-market rate, the benchmark between buy and sell prices. Banks, exchange counters and transfer apps add a margin of roughly 0.5% to 3%, and some add a fixed fee too."),
        ("Does the converter send my numbers anywhere?",
         "No. The rates are built into the page, and the calculation happens in your browser, so the amounts you type are not uploaded."),
        ("Why does converting back and forth not give me the same amount?",
         "At the mid-market rate it does: converting 100 USD to EUR and back returns 100 USD. In real life you lose a little each way because the provider buys at one price and sells at another (the spread)."),
        ("Can I convert cryptocurrencies?",
         "Not with this tool. It covers 149 official (fiat) currencies. Crypto prices move too fast for a daily reference rate to be useful."),
    ],
}]
