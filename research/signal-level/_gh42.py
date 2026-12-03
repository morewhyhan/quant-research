import json,os,re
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
rows=[]
for fn in set(sf["strategy"])|set(sf["factor"]):
    t=T2.get(fn) or {}; c=C.get(fn) or {}
    fs=[f for f in (t.get("py") or []) if re.search(r"strateg", f, re.I)]
    kind=[]
    if c.get("is_strategy"): kind.append("FT策略")
    elif fn in sf["strategy"]: kind.append("策略")
    if (t.get("npine") or 0)>0: kind.append("Pine%d"%t["npine"])
    if (t.get("nmql") or 0)>0: kind.append("MQL%d"%t["nmql"])
    if fn in sf["factor"]: kind.append("因子")
    rows.append((R[fn].get("stars") or 0, fn, len(fs), t.get("npine") or 0, "/".join(kind), (R[fn].get("desc") or "").strip()[:70]))
rows.sort(reverse=True)
print("union", len(rows))
for r in rows[:45]: print("%4d | %-46s | py%2d | %s | %s"%(r[0], r[1], r[2], r[4], r[5]))