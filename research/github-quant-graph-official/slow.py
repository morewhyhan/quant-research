import json
rows = [json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")][-60:]
rows = [r for r in rows if "ms" in r]
rows.sort(key=lambda r: -r["ms"])
for r in rows[:12]:
    print("%8dms py=%-4d strat=%-3d %s" % (r["ms"], r["npy"], len(r.get("strats") or []), r["_key"]))
import statistics
print("n=%d median=%.0fms mean=%.0fms" % (len(rows), statistics.median([r["ms"] for r in rows]), sum(r["ms"] for r in rows)/len(rows)))
