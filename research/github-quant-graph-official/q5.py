import json, collections
rows=[json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")]
hits=[r for r in rows if len(r.get("strats") or [])==80]
print("repos hitting the 80-per-repo cap:", len(hits))
tot=[r for r in rows if r.get("strats")]
print("repos with strategies:", len(tot))
print("sum entries:", sum(len(r["strats"]) for r in tot))
