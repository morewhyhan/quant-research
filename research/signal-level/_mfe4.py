
import zipfile, json
z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
zf=zipfile.ZipFile(z)
n="backtest-result-2026-11-27_06-49-00_E0V1E64_V26_F40SCALED_LIVE.json"
d=json.loads(zf.read(n))
print(list(d.keys()))
tr=d["trades"]
print(len(tr)); print(list(tr[0].keys()))
