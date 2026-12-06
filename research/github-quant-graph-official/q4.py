import json, collections
rows=[json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")]
repo_ent=collections.Counter(); repo_uniq=collections.defaultdict(set); repo_stars={}
for r in rows:
    st=r.get("strats") or []
    if not st: continue
    repo_ent[r["_key"]]+=len(st)
    repo_stars[r["_key"]]=r.get("stars") or 0
    for s in st: repo_uniq[r["_key"]].add(s["sha"])
by_uniq=sorted(repo_uniq.items(), key=lambda kv: -len(kv[1]))
print("repos with strategies:", len(repo_ent))
print("entries:", sum(repo_ent.values()), "unique:", len({s for v in repo_uniq.values() for s in v}))
print()
print("%-52s %5s %5s %5s" % ("repo","stars","entry","uniq"))
for fn,sh in by_uniq[:25]:
    print("%-52s %5d %5d %5d" % (fn[:52], repo_stars.get(fn,0), repo_ent[fn], len(sh)))
import statistics
u=[len(v) for v in repo_uniq.values()]
print()
print("median uniq per repo:", statistics.median(u), "mean: %.1f" % (sum(u)/len(u)))
for lo,hi,lab in [(1,1,"1"),(2,5,"2-5"),(6,20,"6-20"),(21,100,"21-100"),(101,10**9,"100+")]:
    c=[x for x in u if lo<=x<=hi]
    print("repos with %-7s unique strategies: %3d (%.1f%%), cover %5d uniq" % (lab, len(c), 100.0*len(c)/len(u), sum(c)))
