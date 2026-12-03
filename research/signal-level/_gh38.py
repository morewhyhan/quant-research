import json,os,re
D="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph/data"
def raw(n):
    p=os.path.join(D,n); out=[]
    if os.path.exists(p):
        for line in open(p):
            line=line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out
R={}; S={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
for c in raw("code.jsonl"): S[c["full_name"]]=c
st=[fn for fn,c in S.items() if c["is_strategy"]]
print(len(st))
for fn in sorted(st, key=lambda f: -(R[f].get("stars") or 0)):
    print("%4d %-52s %s"%(R[fn].get("stars") or 0, fn, (R[fn].get("desc") or "")[:60]))