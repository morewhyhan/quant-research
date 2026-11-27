import glob, json, zipfile, collections

for tag in ("pt_2025", "fin_2026", "pt_2026"):
    zs = glob.glob(f"/mnt/d/crypto-data/bt_{tag}/*.zip")
    if not zs:
        print(tag, "no zip")
        continue
    z = zipfile.ZipFile(zs[0])
    name = [n for n in z.namelist() if n.endswith(".json")][0]
    d = json.loads(z.read(name))
    st = d["strategy"][list(d["strategy"])[0]]
    tr = st["trades"]
    print(f"== {tag}: {len(tr)} trades  mean {sum(t['profit_ratio'] for t in tr) / len(tr) * 100:+.3f}%")
    agg = collections.defaultdict(lambda: [0, 0.0])
    for t in tr:
        a = agg[t["exit_reason"]]
        a[0] += 1
        a[1] += t["profit_ratio"]
    for k, (n, s) in sorted(agg.items(), key=lambda kv: kv[1][1]):
        print(f"   {k:<22} n={n:>5}  sum={s * 100:>9.1f}pp  mean={s / n * 100:>7.3f}%")
    for name_, g in (("short", [t for t in tr if t.get("is_short")]),
                     ("long", [t for t in tr if not t.get("is_short")])):
        if g:
            print(f"   [{name_}] n={len(g):>5} mean={sum(t['profit_ratio'] for t in g) / len(g) * 100:+.3f}%")
    print("   worst:", ", ".join(f"{t['pair']} {t['profit_ratio'] * 100:+.1f}%"
                                 for t in sorted(tr, key=lambda t: t["profit_ratio"])[:3]))
    print("   best :", ", ".join(f"{t['pair']} {t['profit_ratio'] * 100:+.1f}%"
                                 for t in sorted(tr, key=lambda t: -t["profit_ratio"])[:3]))
