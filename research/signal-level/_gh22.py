import json,os
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/data/edges.jsonl"
rows=[json.loads(l) for l in open(D) if l.strip()]
keep=[r for r in rows if (r.get("n") or 0) > 0]
open(D,"w").write("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in keep))
print("edges kept", len(keep), "dropped", len(rows)-len(keep))