import json, zipfile, subprocess
p = "/mnt/d/crypto-data/bt_fin_2026/backtest-result-2026-11-19_03-23-56.zip"
z = zipfile.ZipFile(p)
name = [n for n in z.namelist() if n.endswith(".json") and "config" not in n][0]
S = json.loads(z.read(name))["strategy"]
S = S[list(S.keys())[0]]
bt = set(S["pairlist"])
print("bt pairs", len(bt))
print(sorted(x.split("/")[0] for x in bt)[:10])
