import json, collections
rows=[json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")]
last=rows[-3000:]
e=collections.Counter()
for r in last:
    if r.get("err"): e[r["err"][:45]]+=1
print("last3000 with err:", sum(e.values()))
for k,v in e.most_common(6): print("  %-47s %d" % (k,v))
print("last3000 via tar:", sum(1 for r in last if r.get("via")=="tar"))
print("last3000 with py:", sum(1 for r in last if r.get("npy")))
