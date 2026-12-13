"""Daily exchange-rate snapshots for the currency converter and pair pages.

Source: fawazahmed0 exchange-api (free, no key, CC0), read from its npm package
@fawazahmed0/currency-api, which publishes one version per day (e.g. 2026.12.9).
Rates are fetched at BUILD time and cached in data/currency/ so a build without
network access still works (it reuses the newest cached day). Visitors never call the API.
"""
import json, os, io, tarfile, datetime, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(ROOT, "data", "currency")
PKG = "https://registry.npmjs.org/@fawazahmed0/currency-api"
HISTORY_DAYS = 30

def _get(url, timeout=40):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return r.read()

def _fiat_codes(country_json):
    codes = {v["currency_code"].lower() for v in country_json.values() if v.get("currency_code")}
    codes.add("eur")
    return codes

def refresh(days=HISTORY_DAYS + 6, verbose=True):
    """Download any missing daily snapshots for the last `days` days. Safe to fail."""
    os.makedirs(DIR, exist_ok=True)
    try:
        meta = json.loads(_get(PKG))
    except Exception as e:  # offline build: keep the cache
        if verbose:
            print(f"currency: registry not reachable ({e}); using cached rates")
        return False
    cutoff = datetime.date.today() - datetime.timedelta(days=days)
    wanted = []
    for v, info in meta.get("versions", {}).items():
        try:
            y, m, d = (int(x) for x in v.split("."))
            day = datetime.date(y, m, d)
        except ValueError:
            continue
        if day >= cutoff and not os.path.exists(os.path.join(DIR, f"{day.isoformat()}.json")):
            wanted.append((day, info["dist"]["tarball"]))
    for day, url in sorted(wanted):
        try:
            tf = tarfile.open(fileobj=io.BytesIO(_get(url, 90)), mode="r:gz")
            usd = json.load(tf.extractfile("package/v1/currencies/usd.json"))
            names_path = os.path.join(DIR, "names.json")
            country = json.load(tf.extractfile("package/v1/country.json"))
            fiat = _fiat_codes(country)
            names = json.load(tf.extractfile("package/v1/currencies.json"))
            json.dump({c: names[c] for c in sorted(fiat) if c in names and c in usd["usd"]},
                      open(names_path, "w"), indent=0, ensure_ascii=False)
            rates = {c: r for c, r in sorted(usd["usd"].items()) if c in fiat and r}
            json.dump({"date": usd["date"], "base": "usd", "rates": rates},
                      open(os.path.join(DIR, f"{day.isoformat()}.json"), "w"), separators=(",", ":"))
            if verbose:
                print(f"currency: cached {day} ({len(rates)} currencies)")
        except Exception as e:
            if verbose:
                print(f"currency: could not fetch {day}: {e}")
    return True

LONG_DIR = os.path.join(DIR, "long")
LONG_AGO = (90, 180, 365)

def refresh_long(latest_day, verbose=True):
    """Fetch the snapshots from about 3, 6 and 12 months before latest_day (for the year comparison)."""
    os.makedirs(LONG_DIR, exist_ok=True)
    try:
        meta = json.loads(_get(PKG))
    except Exception as e:
        if verbose:
            print(f"currency: registry not reachable ({e}); using cached long-range rates")
        return
    versions = {}
    for v, info in meta.get("versions", {}).items():
        try:
            versions[datetime.date(*(int(x) for x in v.split(".")))] = info["dist"]["tarball"]
        except (ValueError, TypeError):
            pass
    for ago in LONG_AGO:
        target = latest_day - datetime.timedelta(days=ago)
        for shift in range(0, 6):  # nearest published day on or before the target
            day = target - datetime.timedelta(days=shift)
            if day in versions:
                break
        else:
            continue
        out = os.path.join(LONG_DIR, f"{day.isoformat()}.json")
        if os.path.exists(out):
            continue
        try:
            tf = tarfile.open(fileobj=io.BytesIO(_get(versions[day], 90)), mode="r:gz")
            usd = json.load(tf.extractfile("package/v1/currencies/usd.json"))
            json.dump({"date": usd["date"], "base": "usd", "rates": {c: r for c, r in sorted(usd["usd"].items()) if r}},
                      open(out, "w"), separators=(",", ":"))
            if verbose:
                print(f"currency: cached long-range {day}")
        except Exception as e:
            if verbose:
                print(f"currency: could not fetch {day}: {e}")

def load_long(latest_day):
    """{days_ago: snapshot} for 90, 180 and 365 days before latest_day, from the cache."""
    out = {}
    if not os.path.isdir(LONG_DIR):
        return out
    snaps = {datetime.date.fromisoformat(f[:10]): f for f in os.listdir(LONG_DIR) if f.endswith(".json")}
    for ago in LONG_AGO:
        target = latest_day - datetime.timedelta(days=ago)
        near = [d for d in snaps if 0 <= (target - d).days <= 5]
        if near:
            out[ago] = json.load(open(os.path.join(LONG_DIR, snaps[max(near)])))
    return out

def load(history_days=HISTORY_DAYS):
    """Returns (latest, history, names). latest = {'date', 'rates'}; history = list oldest->newest."""
    files = sorted(f for f in os.listdir(DIR) if f[:4].isdigit())
    if not files:
        raise RuntimeError("No cached currency data. Run currency_data.refresh() with network access.")
    snaps = [json.load(open(os.path.join(DIR, f))) for f in files]
    latest = snaps[-1]
    end = datetime.date.fromisoformat(latest["date"])
    start = end - datetime.timedelta(days=history_days)
    history = [s for s in snaps if datetime.date.fromisoformat(s["date"]) >= start]
    names = json.load(open(os.path.join(DIR, "names.json")))
    return latest, history, names

def cross(rates, a, b):
    """Units of currency b for 1 unit of currency a, from USD-based rates."""
    return rates[b] / rates[a]

if __name__ == "__main__":
    refresh()
    latest, history, names = load()
    print(latest["date"], len(latest["rates"]), "currencies;", len(history), "days of history")
