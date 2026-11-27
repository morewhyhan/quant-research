import json, zipfile, pandas as pd, numpy as np
p = "/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"
z = zipfile.ZipFile(p)
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
d = json.loads(z.read(name))
strat = list(d["strategy"].keys())[0]
df = pd.DataFrame(d["strategy"][strat]["trades"])
df["r"] = df["profit_ratio"] * 100
print("BT", strat, "n", len(df), "mean %.3f" % df.r.mean(), "sd %.2f" % df.r.std(),
      "win %.1f%%" % (100 * (df.r > 0).mean()),
      "avgwin %.2f" % df[df.r > 0].r.mean(), "avgloss %.2f" % df[df.r <= 0].r.mean(),
      "sum %.1f" % df.r.sum(), "dur %.1f h" % df["trade_duration"].mean() if "trade_duration" in df else "")
df["dur_h"] = (df["close_timestamp"] - df["open_timestamp"]) / 3.6e12
print("dur median %.2f h, mean %.2f" % (df.dur_h.median(), df.dur_h.mean()))
print("\nBY SIDE"); print(df.groupby("is_short").r.agg(["count", "mean", "sum"]).round(3))
print("\nEXIT MIX (share %, mean)")
g = df.groupby("exit_reason").r.agg(["count", "mean", "sum"])
g["share"] = (100 * g["count"] / len(df)).round(1)
print(g.sort_values("count", ascending=False).head(12).round(2).to_string())
print("\nquantiles", np.round(np.percentile(df.r, [1,5,10,25,50,75,90,95,99]),2))