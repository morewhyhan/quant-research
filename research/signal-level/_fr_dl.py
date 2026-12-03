import io, os, sys, zipfile, json
import pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor, as_completed

PROXY = None  # proxy down; data.binance.vision reachable directly
OUT = "/mnt/d/crypto-data/funding_all.parquet"
t = pd.read_csv("/mnt/d/crypto-data/bt_bhist/trades.csv.gz", parse_dates=["open_date", "close_date"])
t["sym"] = t.pair.str.replace("/USDT:USDT", "", regex=False)
t["om"] = t.open_date.dt.strftime("%Y-%m")
t["cm"] = t.close_date.dt.strftime("%Y-%m")

jobs = set()
for s, g in t.groupby("sym"):
    lo = g.om.min(); hi = g.cm.max()
    for m in pd.period_range(lo, hi, freq="M"):
        jobs.add((s, str(m)))
jobs = sorted(jobs)
print("jobs", len(jobs), flush=True)

def fetch(job):
    s, m = job
    url = "https://data.binance.vision/data/futures/um/monthly/fundingRate/%s/%s-fundingRate-%s.zip" % (s, s, m)
    for _ in range(3):
        try:
            r = requests.get(url, proxies=PROXY, timeout=30)  # noqa: direct
            if r.status_code == 404:
                return []
            r.raise_for_status()
            z = zipfile.ZipFile(io.BytesIO(r.content))
            n = z.namelist()[0]
            df = pd.read_csv(io.BytesIO(z.read(n)))
            df.columns = [c.strip().lower() for c in df.columns]
            df["symbol"] = s
            return df[["symbol", "calc_time", "funding_interval_hours", "last_funding_rate"]].values.tolist()
        except Exception:
            continue
    return None

rows, done, miss = [], 0, 0
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch, j): j for j in jobs}
    for f in as_completed(futs):
        done += 1
        r = f.result()
        if r is None:
            miss += 1
        else:
            rows.extend(r)
        if done % 1000 == 0:
            print("done %d/%d rows=%d fail=%d" % (done, len(jobs), len(rows), miss), flush=True)

df = pd.DataFrame(rows, columns=["symbol", "calc_time", "interval", "rate"])
df["calc_time"] = df.calc_time.astype("int64")
df["rate"] = df.rate.astype(float)
df = df.drop_duplicates(["symbol", "calc_time"]).sort_values(["symbol", "calc_time"])
df.to_parquet(OUT, index=False)
print("saved", OUT, len(df), "symbols", df.symbol.nunique(), "fail", miss)
