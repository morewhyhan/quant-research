import glob, json, os, zipfile, collections

def load(tag):
    zs = glob.glob(f"/mnt/d/crypto-data/bt_{tag}/*.zip")
    if not zs:
        return None
    zp = max(zs, key=os.path.getmtime)
    z = zipfile.ZipFile(zp)
    d = json.loads(z.read([n for n in z.namelist() if n.endswith(".json")][0]))
    return d["strategy"][list(d["strategy"])[0]]["trades"]

for tag in ("fin_2025", "pt_2025", "pt1_2025", "pt4_2025"):
    tr = load(tag)
    if not tr:
        print(tag, "missing")
        continue
    p = sorted((t["profit_ratio"] for t in tr), reverse=True)
    gw = sum(x for x in p if x > 0)
    gl = -sum(x for x in p if x < 0)
    print(f"== {tag}: n={len(p)} mean={sum(p)/len(p)*100:+.3f}% "
          f"gross_win={gw*100:.0f}pp ({gw/len(p)*100:+.2f}%/trade) "
          f"gross_loss={gl*100:.0f}pp ({-gl/len(p)*100:+.2f}%/trade) PF={gw/gl:.3f}")
    agg = collections.defaultdict(lambda: [0, 0.0])
    for t in tr:
        a = agg[t["exit_reason"]]
        a[0] += 1
        a[1] += t["profit_ratio"]
    for k, (n, s) in sorted(agg.items(), key=lambda kv: kv[1][1])[:6]:
        print(f"   {k:<22} n={n:>5} sum={s*100:>9.1f}pp mean={s/n*100:>7.3f}%")
    dur = sum(t.get("trade_duration", 0) for t in tr) / len(tr)
    print(f"   avg duration {dur/60:.2f}h")
