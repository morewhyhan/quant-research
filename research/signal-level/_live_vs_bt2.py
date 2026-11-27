import json, zipfile, pandas as pd, numpy as np
p = "/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"
z = zipfile.ZipFile(p)
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
d = json.loads(z.read(name))
strat = list(d["strategy"].keys())[0]
S = d["strategy"][strat]
print("keys:", [k for k in S.keys()])
# monte carlo for 54 trades
rng = np.random.default_rng(7)
sim = rng.normal(0.541, 3.88, (200000, 54)).sum(1)
print("MC P(sum54 <= -16.02%%) = %.3f" % (sim <= -16.02).mean())
print("MC 5%% quantile of 54-trade sum = %.1f%%" % np.percentile(sim, 5))
