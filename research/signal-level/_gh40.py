#!/usr/bin/env python3
"""Collect READMEs for every repo that really contains strategy or factor code."""
import json, os, re, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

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
def txt(r): return " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
STRW=re.compile(r"strateg|策略", re.I)
FACW=re.compile(r"factor|alpha|因子|alphalens", re.I)
set_s=set(fn for fn,c in C.items() if c["is_strategy"])
set_s|=set(fn for fn,t in T2.items() if (t["npine"] or 0)>0 and STRW.search(txt(R[fn])))
set_s|=set(fn for fn,t in T2.items() if (t["nmql"] or 0)>0 and STRW.search(txt(R[fn])))
set_f=set(fn for fn,t in T2.items() if (t.get("factor_files") or []) and (t["npy"] or 0)>0)
set_f|=set(fn for fn,t in T2.items() if FACW.search(txt(R[fn])) and (t["npy"] or 0)>0)
allr=sorted(set_s|set_f)
print("strategy", len(set_s), "factor", len(set_f), "union", len(allr), flush=True)
json.dump({"strategy":sorted(set_s),"factor":sorted(set_f)}, open(os.path.join(D,"sf_repos.json"),"w"), indent=1)

def fetch(fn):
    br=R[fn].get("branch") or "main"
    for name in ["README.md","readme.md","README.rst","README.txt","README"]:
        url="https://raw.githubusercontent.com/%s/%s/%s"%(fn,br,name)
        for i in range(3):
            try:
                r=requests.get(url, timeout=30, headers={"User-Agent":"crawler"})
                if r.status_code==200: return name, r.text[:60000]
                if r.status_code==404: break
            except Exception: pass
            time.sleep(1+i)
    return None, ""

OUT=os.path.join(D,"sf_readmes.jsonl")
done={json.loads(l)["_key"] for l in open(OUT)} if os.path.exists(OUT) else set()
todo=[fn for fn in allr if fn not in done]
print("fetch", len(todo), flush=True)
def work(fn):
    nm,t=fetch(fn)
    with open(OUT,"a") as f:
        f.write(json.dumps({"_key":fn,"name":nm,"chars":len(t)},ensure_ascii=False)+"\n")
    if t:
        os.makedirs(os.path.join(G,"readmes",fn.replace("/","__")), exist_ok=True)
        open(os.path.join(G,"readmes",fn.replace("/","__"),"README.md"),"w").write(t)
with ThreadPoolExecutor(max_workers=6) as ex:
    futs=[ex.submit(work,fn) for fn in todo]
    for i,fu in enumerate(as_completed(futs)):
        fu.result()
        if (i+1)%50==0: print("ok",i+1,flush=True)
print("done", flush=True)