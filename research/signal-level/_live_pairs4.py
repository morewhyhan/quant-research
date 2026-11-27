import json, zipfile, pandas as pd
live = pd.read_csv("/tmp/live_trades.csv")
live["base"] = live.pair.str.split("/").str[0]
z = zipfile.ZipFile("/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip")
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
S = json.loads(z.read(name))["strategy"]
S = S[list(S.keys())[0]]
bt = set(x.split("/")[0] for x in S["pairlist"])
wl = set(open("/tmp/live_pairs.txt").read().split(chr(10)))
print("live whitelist", len(wl), "overlap with bt pool", len(wl & bt))
out = live[~live.base.isin(bt)]
print("live trades", len(live), "on pairs NOT in bt pool:", len(out), "pnl", round(out.close_profit_abs.sum(), 2))
print("distinct live pairs", live.base.nunique(), "not in bt:", sorted(set(live.base) - bt))
print("pnl on in-bt pairs", round(live[live.base.isin(bt)].close_profit_abs.sum(), 2))
print(live.groupby("base").close_profit_abs.sum().sort_values().head(6).round(2).to_string())
