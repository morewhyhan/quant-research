import glob, json, zipfile
p=sorted(glob.glob("/mnt/d/crypto-data/bt_bhist/M202506/backtest-result-*.zip"))[-1]
z=zipfile.ZipFile(p); n=[x for x in z.namelist() if x.endswith(".json") and "config" not in x and "meta" not in x][0]
j=json.loads(z.read(n)); s=j["strategy"][list(j["strategy"])[0]]
tr=s["trades"][0]
print({k:tr[k] for k in tr if "fee" in k or k in ("stake_amount","amount","leverage","profit_abs","profit_ratio")})
print("keys:", [k for k in tr if "fee" in k])
