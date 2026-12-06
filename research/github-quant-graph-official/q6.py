import json, statistics
rows=[json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")]
tot=len(rows)
tar=sum(1 for r in rows if r.get("via")=="tar")
big=sum(1 for r in rows if r.get("big"))
err=sum(1 for r in rows if r.get("err"))
last=[r for r in rows if r.get("ts",0) > 0][-800:]
ms=[r["ms"] for r in last if r.get("ms")]
print("total", tot, "tar", tar, "big", big, "err", err, "errrate %.2f%%" % (100.0*err/tot))
print("last800: median %.0fms mean %.0fms p90 %.0fms" % (statistics.median(ms), sum(ms)/len(ms), sorted(ms)[int(len(ms)*0.9)]))
big_ms=[r["ms"] for r in last if r.get("big") and r.get("ms")]
print("big path n=%d median=%.0f" % (len(big_ms), statistics.median(big_ms) if big_ms else 0))
