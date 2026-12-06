import json, collections, re
rows=[json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")]
ent=[]
for r in rows:
    for s in (r.get("strats") or []):
        ent.append((r, s))
print("repos with >=1 strat:", sum(1 for r in rows if r.get("strats")))
print("strategy entries:", len(ent))
sha=collections.Counter(s["sha"] for _,s in ent)
print("unique code fingerprints:", len(sha))
dup=sum(v-1 for v in sha.values() if v>1)
print("entries that are exact duplicates of another:", dup, "%.1f%%" % (100.0*dup/len(ent)))
print("top duplicated fingerprints:", sha.most_common(5))
nfi=[e for e in ent if re.search(r"(nfi|nostalgia)", (e[0]["_key"]+" "+e[1]["file"]), re.I)]
print("entries in NFI-named repo/path:", len(nfi))
nfi_sha=collections.Counter(s["sha"] for r,s in nfi)
print("  distinct NFI code fingerprints:", len(nfi_sha))
samples=sum(len(r.get("samples") or []) for r in rows)
print("sample/fixture strategies (excluded from strats):", samples)
bt=[e for e in ent if e[0].get("bt")]
print("entries in repos that contain backtest-result files:", len(bt))
params=[e for e in ent if (e[1].get("params") or 0)>0]
print("entries with *Parameter:", len(params))
per=collections.Counter(r["_key"] for r,s in ent)
print("repos with exactly 1 strategy:", sum(1 for v in per.values() if v==1))
print("repos with >=10 strategies:", sum(1 for v in per.values() if v>=10))
print("legacy api:", sum(1 for r,s in ent if s.get("legacy")))
