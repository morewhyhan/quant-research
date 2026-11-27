
import zipfile, json
z="/mnt/d/crypto-data/bt_scaled_2026/backtest-result-2026-11-27_06-49-00.zip"
zf=zipfile.ZipFile(z)
print(zf.namelist()[:10])
for n in zf.namelist()[:3]:
    if n.endswith(".json"):
        d=json.loads(zf.read(n))
        print(n, list(d.keys())[:12])
