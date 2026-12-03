import json,os,re,collections
G="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph"
D=os.path.join(G,"data")
def raw(n):
    p=os.path.join(D,n); out=[]
    if os.path.exists(p):
        for line in open(p):
            line=line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out
R={}; C={}; T2={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
for c in raw("code.jsonl"): C[c["full_name"]]=c
for t in raw("trees2.jsonl"): T2[t["_key"]]=t
sf=json.load(open(os.path.join(D,"sf_repos.json")))
# count real strategy .py files
tot=0; per={}
for fn in sf["strategy"]:
    t=T2.get(fn) or {}
    fs=[f for f in (t.get("py") or []) if re.search(r"strateg", f, re.I)]
    # also count all py in strategy repos that look like strategy modules
    per[fn]=len(fs); tot+=len(fs)
print("total strategy-named .py files (capped at 80 py/repo):", tot)
print("repos with >=1 strategy file:", sum(1 for v in per.values() if v>0))
print("--- top by strategy file count")
for fn,v in sorted(per.items(), key=lambda kv:-kv[1])[:15]: print(v, fn, (R[fn].get("stars") or 0))