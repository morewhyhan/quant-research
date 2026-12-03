import csv, json, collections
CSV = "/mnt/d/crypto-data/bin_monthly_qv.csv"
OUT = "/mnt/d/crypto-data/bin_pools_2025.json"
STABLE = {"USDC","FDUSD","TUSD","BUSD","DAI","USDP","EUR","USDT","PAXG","AEUR","USD1","XUSD"}
bars = collections.defaultdict(dict)
qv = collections.defaultdict(dict)
with open(CSV) as f:
    for r in csv.DictReader(f):
        bars[r["month"]][r["symbol"]] = int(r["bars"])
        qv[r["month"]][r["symbol"]] = float(r["quote_volume"])
months = [f"2025{m:02d}" for m in range(1, 13)]
prev = {"202501": "202412"}
for i in range(1, 12):
    prev[f"2025{i+1:02d}"] = f"2025{i:02d}"
pools, stats = {}, {}
for m in months:
    pm = prev[m]
    cur = bars.get(m, {})
    cands = []
    for s, v in qv.get(pm, {}).items():
        if s in STABLE:
            continue
        if cur.get(s, 0) < 500:
            continue
        cands.append((v, s))
    cands.sort(reverse=True)
    sel = [s for _, s in cands[:200]]
    pools[m] = sel
    stats[m] = {
        "rank_month": pm,
        "candidates": len(cands),
        "selected": len(sel),
        "top": sel[:8],
        "cutoff_qv": round(cands[199][0] / 1e6, 1) if len(cands) >= 200 else None,
        "new_in": None if m == "202501" else len(set(sel) - set(pools[prev[m]][:200])),
    }
    print(m, stats[m], flush=True)
json.dump({"pools": pools, "stats": stats}, open(OUT, "w"), indent=1)
print("WROTE", OUT, flush=True)
