import json
import pandas as pd

df = pd.read_csv("/mnt/d/crypto-data/bin_qv_hist.csv", dtype={"symbol": str, "month": str})
months = sorted(df.month.unique())
d = {m: df[df.month == m].set_index("symbol") for m in months}
pools, stats = {}, {}
for i, m in enumerate(months):
    cur = d[m]
    if i == 0:
        prev = cur
        src = "same-month(first)"
    else:
        prev = d[months[i - 1]]
        src = months[i - 1]
    cand = cur[cur.bars >= 500].index
    scored = prev.loc[prev.index.intersection(cand), "quote_volume"].sort_values(ascending=False)
    picked = list(scored.index[:200])
    pools[m] = picked
    stats[m] = {"n": len(picked), "src": src, "cand": int(len(cand)),
                "cut": float(scored.iloc[199]) if len(scored) > 199 else None}
json.dump({"pools": pools, "stats": stats}, open("/mnt/d/crypto-data/bin_pools_hist.json", "w"), indent=1)
for m in months:
    print(m, stats[m])
print("months", len(months), months[0], months[-1])
print("avg pool", sum(v["n"] for v in stats.values()) / len(stats))
