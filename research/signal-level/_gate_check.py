"""Verify the gate: every RNG-run entry must have BTC 24h-range position >= 0.20."""
import glob, json, zipfile

import pandas as pd

D = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
btc = pd.read_feather(f"{D}/BTC_USDT_USDT-5m-futures.feather").sort_values("date")
btc["date"] = pd.to_datetime(btc["date"], utc=True)
hi = btc["high"].rolling(288, min_periods=288).max()
lo = btc["low"].rolling(288, min_periods=288).min()
btc["rng"] = ((btc["close"] - lo) / (hi - lo)).shift(1)
ser = btc.set_index("date")["rng"]

for p in sorted(glob.glob("/mnt/d/crypto-data/bt/*.zip")):
    with zipfile.ZipFile(p) as z:
        name = [n for n in z.namelist() if n.endswith(".json")][0]
        d = json.loads(z.read(name))
    tr = pd.DataFrame(d["strategy"][next(iter(d["strategy"]))]["trades"])
    tr["open"] = pd.to_datetime(tr["open_date"], utc=True)
    tr["rng"] = tr["open"].map(ser)
    print(p.split("/")[-1][:28], "n", len(tr), "rng<0.2:", int((tr["rng"] < 0.2).sum()),
          "nan:", int(tr["rng"].isna().sum()), "mean rng", round(float(tr["rng"].mean()), 3),
          "win%", round(float(tr["profit_ratio"].gt(0).mean()) * 100, 1))
    print("   first entries:", tr["open"].dt.strftime("%m-%d %H:%M").head(6).tolist())
