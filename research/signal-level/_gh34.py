#!/usr/bin/env python3
"""Fetch a few code files per repo to verify strategy / factor content."""
import json, os, re, time, threading, base64
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOK,"Accept":"application/vnd.github+json"}
G="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph"
DATA=os.path.join(G,"data")
OUT=os.path.join(DATA,"code.jsonl")
LOCK=threading.Lock()

def raw(n):
    p=os.path.join(DATA,n); out=[]
    if os.path.exists(p):
        for line in open(p):
            line=line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out

def fetch(fn, br, path):
    url="https://raw.githubusercontent.com/%s/%s/%s"%(fn,br,path)
    for i in range(3):
        try:
            r=requests.get(url, headers={"User-Agent":"crawler"}, timeout=30)
            if r.status_code==200: return r.text
            if r.status_code==404: return ""
        except Exception: pass
        time.sleep(1+i)
    return ""

T={json.loads(l)["_key"]: json.loads(l) for l in open(os.path.join(DATA,"trees.jsonl"))}
R={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
done={json.loads(l)["_key"] for l in open(OUT)} if os.path.exists(OUT) else set()
todo=[fn for fn,t in T.items() if fn not in done and (t.get("npy") or 0)>0]
print("repos with py:", len(todo), flush=True)

STR=re.compile(r"IStrategy|populate_indicators|populate_entry_trend|populate_exit_trend|class\s+\w*Strategy", re.I)
FAC=re.compile(r"factor|alpha|zscore|zscores|IC\b|cross_section", re.I)

def work(fn):
    t=T[fn]; br=t.get("branch") or "main"
    files=t.get("py") or []
    pick=[]
    for f in files:
        if re.search(r"strateg|signal|factor|alpha", f, re.I): pick.append(f)
    for f in files:
        if len(pick)>=3: break
        if f not in pick: pick.append(f)
    texts=[]
    for f in pick[:3]:
        c=fetch(fn,br,f)
        if c: texts.append(c[:20000])
    blob="\n".join(texts)
    row={"_key":fn,"full_name":fn,"npy":t.get("npy"),"files_checked":len(texts),
         "is_strategy":bool(STR.search(blob)),"has_factor":bool(FAC.search(blob)),
         "strategy_files":t.get("strat_files",[])[:5],"factor_files":t.get("factor_files",[])[:5]}
    with LOCK:
        with open(OUT,"a") as f: f.write(json.dumps(row,ensure_ascii=False)+"\n")

n=0
with ThreadPoolExecutor(max_workers=8) as ex:
    futs=[ex.submit(work,fn) for fn in todo]
    for fu in as_completed(futs):
        fu.result(); n+=1
        if n%100==0: print("code done",n,"/",len(todo),flush=True)
print("done", flush=True)