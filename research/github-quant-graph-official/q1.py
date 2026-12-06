import json, collections
tot=0; unres=0; noparam=0; nind=0; keys=collections.Counter()
sample=None
for l in open("data/classified.jsonl", encoding="utf-8"):
    r=json.loads(l)
    for s in (r.get("strats") or []):
        tot+=1
        keys.update(s.keys())
        if s.get("unres"): unres+=1
        if not (s.get("nparam") or 0): noparam+=1
        if (s.get("nind") or 0)==0: nind+=1
        if sample is None: sample=s
print("strat entries", tot)
print("with unresolved imports", unres)
print("with zero *Parameter", noparam)
print("with zero indicator match", nind)
print("keys", list(keys.items())[:20])
print("sample", json.dumps(sample, ensure_ascii=False)[:600])
