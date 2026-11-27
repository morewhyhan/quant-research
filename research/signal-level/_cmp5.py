import json, zipfile, glob, os, pandas as pd
zips = sorted(glob.glob("/mnt/d/crypto-data/bt_replica_signals/*.zip"), key=os.path.getmtime)
z = zipfile.ZipFile(zips[-1]); n = [x for x in z.namelist() if x.endswith(".json") and "config" not in x][0]
S = json.loads(z.read(n))["strategy"]; S = S[list(S.keys())[0]]
sig = pd.DataFrame(S["trades"])
sig["open_ts"] = pd.to_datetime(sig.open_timestamp, unit="ms", utc=True).dt.tz_localize(None)
live = pd.read_csv("/tmp/live_trades.csv")
live["open_ts"] = pd.to_datetime(live.open_date)
for pair in ["PIEVERSE/USDT:USDT", "AKE/USDT:USDT"]:
    print("=== " + pair)
    a = live[live.pair == pair][["open_ts", "is_short", "enter_tag", "exit_reason", "close_profit"]]
    a = a.assign(src="LIVE", pct=(a.close_profit * 100).round(2))
    b = sig[sig.pair == pair][["open_ts", "is_short", "enter_tag", "exit_reason", "profit_ratio"]]
    b = b.assign(src="BT", pct=(b.profit_ratio * 100).round(2))
    c = pd.concat([a[["open_ts", "src", "is_short", "enter_tag", "exit_reason", "pct"]],
                   b[["open_ts", "src", "is_short", "enter_tag", "exit_reason", "pct"]]]).sort_values("open_ts")
    print(c.to_string(index=False))
