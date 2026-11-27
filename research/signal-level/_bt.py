import glob, json, os, zipfile

for p in sorted(glob.glob("/mnt/d/crypto-data/bt/*.zip")):
    with zipfile.ZipFile(p) as z:
        name = [n for n in z.namelist() if n.endswith(".json")][0]
        d = json.loads(z.read(name))
    k = next(iter(d["strategy"]))
    st = d["strategy"][k]
    print(f"{os.path.basename(p)[:34]:36s} {k:32s} n={st['total_trades']:5d} "
          f"profit={st['profit_total']*100:9.1f}%  pf={st['profit_factor']:5.2f}")
