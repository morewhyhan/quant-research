import json, collections
rows=[json.loads(l) for l in open("data/classified.jsonl", encoding="utf-8")]
ent=[]; repos=0
for r in rows:
    st=r.get("strats") or []
    if st: repos+=1
    for s in st: ent.append(s)
sha=collections.Counter(s["sha"] for s in ent)
print("repos_scanned", len(rows))
print("repos_with_strategy", repos)
print("entries", len(ent))
print("unique", len(sha))
print("legacy", sum(1 for s in ent if s.get("legacy")))
print("unres", sum(1 for s in ent if s.get("unres")))
print("with_params", sum(1 for s in ent if (s.get("params") or 0)>0))
print("bt_repos_entries", sum(1 for r in rows if r.get("bt") for s in (r.get("strats") or [])))
print("samples", sum(len(r.get("samples") or []) for r in rows))
print("facts", sum(len(r.get("facts") or []) for r in rows))
