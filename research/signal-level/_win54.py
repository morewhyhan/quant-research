import json, zipfile, pandas as pd, numpy as np
z = zipfile.ZipFile("/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip")
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
S = json.loads(z.read(name))["strategy"]
S = S[list(S.keys())[0]]
df = pd.DataFrame(S["trades"]).sort_values("open_timestamp").reset_index(drop=True)
r = df.profit_ratio.values * 100
w = 54
sums = np.convolve(r, np.ones(w), "valid")
print("windows", len(sums), "min %.1f  p1 %.1f  p5 %.1f  p25 %.1f  median %.1f  p95 %.1f  max %.1f"
      % (np.min(sums), *np.percentile(sums, [1, 5, 25, 50, 95]), np.max(sums)))
print("share of 54-trade windows that lose money: %.1f%%" % (100 * (sums < 0).mean()))
print("share worse than live -16.02%%: %.1f%% (%d windows)" % (100 * (sums <= -16.02).mean(), (sums <= -16.02).sum()))
# rolling 54-trade starting from trade 0 sequential non-overlap
seq = [r[i:i+w].sum() for i in range(0, len(r) - w + 1, w)]
print("non-overlapping 54-blocks:", [round(x, 1) for x in seq])
