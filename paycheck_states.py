# State income tax data for the paycheck calculator's state dropdown.
# Source: Tax Foundation, "State Individual Income Tax Rates and Brackets, 2026" (table as of 11 Feb 2026,
# https://taxfoundation.org/data/all/state/state-income-tax-rates-2026/), corrected for later laws:
#  - Georgia HB 463 (2026): 4.99% from 1 Jan 2026, standard deduction $15,000 / $30,000 (Georgia DOR).
#  - 2027 rates already set by law: Indiana 2.9% (DOR Departmental Notice No. 1, Dec 2026), North Carolina 3.49%,
#    Mississippi 3.75% over $10,000, Nebraska top rate 3.99%, Montana 4.7% band to $65,000 / $130,000 and 5.4% above.
# Not applied (noted on the page): Colorado's 2027 brackets (Amendment 87, legal challenge pending), Hawaii's 2027
# bracket changes, Rhode Island's 2027 1% surtax over $1 million.
# Brackets are (lower bound of taxable income, rate %). sd = standard deduction (single, joint) or "fed" for states
# that start from federal taxable income; ex = personal exemption deduction; cr = personal exemption credit.
# Head of household uses the single figures (an estimate). Update every January.

S = {
 "AL": dict(n="Alabama", y=2026, b=[(0,2),(500,4),(3000,5)], m=[(0,2),(1000,4),(6000,5)], sd="al", ex=(1500,3000), fedded=True,
            note="Alabama lets you deduct federal income tax, which this estimate does. Some cities (such as Birmingham) add an occupational tax."),
 "AK": dict(n="Alaska", y=2026, none=True),
 "AZ": dict(n="Arizona", y=2026, b=[(0,2.5)], sd=(8350,16700)),
 "AR": dict(n="Arkansas", y=2026, b=[(0,2),(4600,3.9)], sd=(2470,4940), cr=(29,58), approx=True,
            note="Arkansas uses separate low-income tax tables for income up to about $92,300, so this is a rough estimate."),
 "CA": dict(n="California", y=2026, b=[(0,1),(11079,2),(26264,4),(41452,6),(57542,8),(72724,9.3),(371479,10.3),(445771,11.3),(742953,12.3),(1000000,13.3)],
            m=[(0,1),(22158,2),(52528,4),(82904,6),(115084,8),(145448,9.3),(742958,10.3),(891542,11.3),(1000000,12.3),(1485906,13.3)],
            sd=(5540,11080), cr=(153,306), sdi=1.3,
            note="Includes California State Disability Insurance (SDI) at 1.3% of wages with no wage cap. Brackets are the 2025 inflation-adjusted widths (2026 widths weren't published yet)."),
 "CO": dict(n="Colorado", y=2026, b=[(0,4.4)], sd="fed",
            note="Colorado voters approved graduated rates for 2027 (Amendment 87), but a legal challenge is pending, so the 4.4% flat rate is used. Denver and Aurora also charge small monthly occupational taxes."),
 "CT": dict(n="Connecticut", y=2026, b=[(0,2),(10000,4.5),(50000,5.5),(100000,6),(200000,6.5),(250000,6.9),(500000,6.99)],
            m=[(0,2),(20000,4.5),(100000,5.5),(200000,6),(400000,6.5),(500000,6.9),(1000000,6.99)], ex=(15000,24000), ctex=True, approx=True,
            note="Connecticut's personal exemption shrinks above $30,000 of income ($48,000 joint), which is included. Its personal tax credits and high-income phase-outs aren't."),
 "DE": dict(n="Delaware", y=2026, b=[(0,0),(2000,2.2),(5000,3.9),(10000,4.8),(20000,5.2),(25000,5.55),(60000,6.6)], sd=(3250,6500), cr=(110,220),
            note="Wilmington also charges a 1.25% city wage tax."),
 "DC": dict(n="District of Columbia", y=2026, b=[(0,4),(10000,6),(40000,6.5),(60000,8.5),(250000,9.25),(500000,9.75),(1000000,10.75)], sd="fed"),
 "FL": dict(n="Florida", y=2026, none=True),
 "GA": dict(n="Georgia", y=2026, b=[(0,4.99)], sd=(15000,30000),
            note="Georgia cut its rate to 4.99% for 2026 (HB 463, backdated to January 1). Further cuts in 2027 depend on revenue tests."),
 "HI": dict(n="Hawaii", y=2026, b=[(0,1.4),(9600,3.2),(14400,5.5),(19200,6.4),(24000,6.8),(36000,7.2),(48000,7.6),(125000,7.9),(175000,8.25),(225000,9),(275000,10),(325000,11)],
            m=[(0,1.4),(19200,3.2),(28800,5.5),(38400,6.4),(48000,6.8),(72000,7.2),(96000,7.6),(250000,7.9),(350000,8.25),(450000,9),(550000,10),(650000,11)],
            sd=(4400,8800), ex=(1144,2288), note="Hawaii changes several rates in 2027; these are the 2026 brackets."),
 "ID": dict(n="Idaho", y=2026, b=[(0,0),(4811,5.3)], m=[(0,0),(9622,5.3)], sd="fed"),
 "IL": dict(n="Illinois", y=2026, b=[(0,4.95)], ex=(2925,5850), excap=(250000,500000)),
 "IN": dict(n="Indiana", y=2027, b=[(0,2.9)], ex=(1000,2000),
            note="Indiana's 2027 rate is 2.9%. Every Indiana county adds its own income tax (roughly 1% to 3%): enter yours as the local rate."),
 "IA": dict(n="Iowa", y=2026, b=[(0,3.8)], sd="fed", cr=(40,80)),
 "KS": dict(n="Kansas", y=2026, b=[(0,5.2),(23000,5.58)], m=[(0,5.2),(46000,5.58)], sd=(3605,8240), ex=(9160,18320)),
 "KY": dict(n="Kentucky", y=2026, b=[(0,3.5)], sd=(3360,3360),
            note="Most Kentucky cities and counties add an occupational license tax: enter it as the local rate."),
 "LA": dict(n="Louisiana", y=2026, b=[(0,3)], sd=(12875,25750)),
 "ME": dict(n="Maine", y=2026, b=[(0,5.8),(27399,6.75),(64849,7.15)], m=[(0,5.8),(54849,6.75),(129749,7.15)], sd=(8350,16700), ex=(5300,10600), approx=True),
 "MD": dict(n="Maryland", y=2026, b=[(0,2),(1000,3),(2000,4),(3000,4.75),(100000,5),(125000,5.25),(150000,5.5),(250000,5.75),(500000,6.25),(1000000,6.5)],
            m=[(0,2),(1000,3),(2000,4),(3000,4.75),(150000,5),(175000,5.25),(225000,5.5),(300000,5.75),(600000,6.25),(1200000,6.5)],
            sd=(3350,6700), ex=(3200,6400), mdex=True,
            note="Every Maryland county adds a local income tax of about 2.25% to 3.3%: enter your county's rate as the local rate."),
 "MA": dict(n="Massachusetts", y=2026, b=[(0,5),(1083150,9)], ex=(4400,8800),
            note="Massachusetts also charges employees a Paid Family and Medical Leave contribution, not included."),
 "MI": dict(n="Michigan", y=2026, b=[(0,4.25)], ex=(5900,11800),
            note="Detroit and about 20 other Michigan cities add a city income tax: enter it as the local rate."),
 "MN": dict(n="Minnesota", y=2026, b=[(0,5.35),(33310,6.8),(109430,7.85),(203150,9.85)], m=[(0,5.35),(48700,6.8),(193480,7.85),(337930,9.85)], sd=(15300,30600)),
 "MS": dict(n="Mississippi", y=2027, b=[(0,0),(10000,3.75)], sd=(2300,4600), ex=(6000,12000),
            note="Mississippi's 2027 rate is 3.75% on taxable income above $10,000."),
 "MO": dict(n="Missouri", y=2026, b=[(0,0),(1348,2),(2696,2.5),(4044,3),(5392,3.5),(6740,4),(8088,4.5),(9436,4.7)], sd="fed", approx=True,
            note="Missouri lets some people deduct part of their federal income tax, which isn't included. Kansas City and St. Louis add a 1% earnings tax."),
 "MT": dict(n="Montana", y=2027, b=[(0,4.7),(65000,5.4)], m=[(0,4.7),(130000,5.4)], sd="fed",
            note="Montana's 2027 rates: 4.7% up to $65,000 of taxable income ($130,000 joint), 5.4% above."),
 "NE": dict(n="Nebraska", y=2027, b=[(0,2.46),(4130,3.51),(24760,3.99)], m=[(0,2.46),(8250,3.51),(49530,3.99)], sd=(8850,17700), cr=(176,352),
            note="Nebraska's top rate falls to 3.99% in 2027; bracket amounts are the 2026 figures."),
 "NV": dict(n="Nevada", y=2026, none=True),
 "NH": dict(n="New Hampshire", y=2026, none=True),
 "NJ": dict(n="New Jersey", y=2026, b=[(0,1.4),(20000,1.75),(35000,3.5),(40000,5.53),(75000,6.37),(500000,8.97),(1000000,10.75)],
            m=[(0,1.4),(20000,1.75),(50000,2.45),(70000,3.5),(80000,5.53),(150000,6.37),(500000,8.97),(1000000,10.75)], ex=(1000,2000),
            note="New Jersey also takes small employee contributions for disability and family leave insurance, not included. Newark charges employers, not employees."),
 "NM": dict(n="New Mexico", y=2026, b=[(0,1.5),(5500,3.2),(16500,4.3),(33500,4.7),(66500,4.9),(210000,5.9)], m=[(0,1.5),(8000,3.2),(25000,4.3),(50000,4.7),(100000,4.9),(315000,5.9)], sd="fed"),
 "NY": dict(n="New York", y=2026, b=[(0,3.9),(8500,4.4),(11700,5.15),(13900,5.4),(80650,5.9),(215400,6.85),(1077550,9.65),(5000000,10.3),(25000000,10.9)],
            m=[(0,3.9),(17150,4.4),(23600,5.15),(27900,5.4),(161550,5.9),(323200,6.85),(2155350,9.65),(5000000,10.3),(25000000,10.9)], sd=(8000,16050),
            note="New York City adds a city income tax of about 3.08% to 3.88% (Yonkers adds a surcharge): enter it as the local rate. Paid family leave and disability contributions aren't included."),
 "NC": dict(n="North Carolina", y=2027, b=[(0,3.49)], sd=(12750,25500), note="North Carolina's 2027 rate is 3.49%."),
 "ND": dict(n="North Dakota", y=2026, b=[(0,0),(48475,1.95),(244825,2.5)], m=[(0,0),(80975,1.95),(298075,2.5)], sd="fed"),
 "OH": dict(n="Ohio", y=2026, b=[(0,0),(26050,2.75)], ohex=True,
            note="Most Ohio cities add a municipal income tax (often 1.5% to 2.5%): enter it as the local rate. School district income taxes aren't included."),
 "OK": dict(n="Oklahoma", y=2026, b=[(0,0),(3750,2.5),(4900,3.5),(7200,4.5)], m=[(0,0),(7500,2.5),(9800,3.5),(14400,4.5)], sd=(6350,12700), ex=(1000,2000)),
 "OR": dict(n="Oregon", y=2026, b=[(0,4.75),(4550,6.75),(11400,8.75),(125000,9.9)], m=[(0,4.75),(9100,6.75),(22800,8.75),(250000,9.9)], sd=(2910,5820), cr=(256,512), crcap=(100000,200000), approx=True,
            note="Oregon lets you subtract part of your federal income tax, which isn't included, so this estimate runs a little high. Oregon also takes a 0.1% statewide transit tax and Paid Leave contributions."),
 "PA": dict(n="Pennsylvania", y=2026, b=[(0,3.07)], pa=True,
            note="Pennsylvania taxes 401(k) contributions, so they aren't subtracted here. Almost every Pennsylvania town adds a local earned income tax (Philadelphia's wage tax is about 3.7%): enter it as the local rate."),
 "RI": dict(n="Rhode Island", y=2026, b=[(0,3.75),(82050,4.75),(186450,5.99)], sd=(11200,22400), ex=(5250,10500),
            note="Rhode Island also takes Temporary Disability Insurance from wages, not included."),
 "SC": dict(n="South Carolina", y=2026, b=[(0,0),(3640,3),(18230,6)], sd="fed"),
 "SD": dict(n="South Dakota", y=2026, none=True),
 "TN": dict(n="Tennessee", y=2026, none=True),
 "TX": dict(n="Texas", y=2026, none=True),
 "UT": dict(n="Utah", y=2026, b=[(0,4.5)], utcr=True, approx=True),
 "VT": dict(n="Vermont", y=2026, b=[(0,3.35),(49400,6.6),(119700,7.6),(249700,8.75)], m=[(0,3.35),(82500,6.6),(199450,7.6),(304000,8.75)], sd=(7650,15300), ex=(5300,10600)),
 "VA": dict(n="Virginia", y=2026, b=[(0,2),(3000,3),(5000,5),(17000,5.75)], sd=(8750,17500), ex=(930,1860)),
 "WA": dict(n="Washington", y=2026, none=True,
            note="Washington has no income tax on wages. Employees do pay WA Cares (long-term care) and Paid Family and Medical Leave premiums, not included."),
 "WV": dict(n="West Virginia", y=2026, b=[(0,2.22),(10000,2.96),(25000,3.33),(40000,4.44),(60000,4.82)], ex=(2000,4000)),
 "WI": dict(n="Wisconsin", y=2026, b=[(0,3.5),(15110,4.4),(51950,5.3),(332720,7.65)], m=[(0,3.5),(20150,4.4),(69260,5.3),(443630,7.65)], sd=(13960,25840), wisd=True, ex=(700,1400)),
 "WY": dict(n="Wyoming", y=2026, none=True),
}


def options():
    return sorted(((k, v["n"]) for k, v in S.items()), key=lambda x: x[1])


def to_js():
    import json
    out = {}
    for k, v in S.items():
        d = {kk: vv for kk, vv in v.items()}
        for key in ("b", "m"):
            if key in d:
                d[key] = [[lo, r] for lo, r in d[key]]
        out[k] = d
    return json.dumps(out, separators=(",", ":"))
