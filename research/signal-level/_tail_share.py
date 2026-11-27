import glob, json, os, zipfile, collections

def newest(tag):
    zs = glob.glob(f"/mnt/d/crypto-data/bt_{tag}/*.zip")
    return max(zs, key=os.path.getmtime) if zs else None

for tag in ("pt_2025", "pt1_2025", "pt4_2025", "fin_2026", "pt_2026"):
    zp = newest(tag)
    if not zp:
        continue
    z = zipfile.ZipFile(zp)
    d = json.loads(z.read([n for n in z.namelist() if n.endswith(".json")][0]))
    tr = d["strategy"][list(d["strategy"])[0]]["trades"]
    p = sorted((t["profit_ratio"] for t in tr), reverse=True)
    tot, gain = sum(p), sum(x for x in p if x > 0)
    print(f"== {tag}  ({os.path.basename(zp)})  n={len(p)}  mean={tot/len(p)*100:+.3f}%  "
          f"gross_win={gain*100:.0f}pp  gross_loss={-sum(x for x in p if x<0)*100:.0f}pp")
    for k in (10, 25, 50, 100):
        c = sum(p[:k])
        print(f"   top{k:>4} = {c*100:>7.0f}pp  {c/gain*100:>5.1f}% of gains")
    for thr in (0.02, 0.05, 0.10):
        c = [x for x in p if x >= thr]
        print(f"   >= {thr:.0%}: {len(c):>4} trades, {sum(c)*100:+.0f}pp")
    agg = collections.defaultdict(lambda: [0, 0.0])
    for t in tr:
        a = agg[t["exit_reason"]]
        a[0] += 1
        a[1] += t["profit_ratio"]
    if "quick_take_30m" in agg:
        n, s = agg["quick_take_30m"]
        print(f"   quick_take_30m: n={n} mean={s/n*100:+.3f}%")
