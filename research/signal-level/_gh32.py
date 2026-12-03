#!/usr/bin/env python3
"""Probe repo trees: which repos actually contain strategies / factors."""
import json, os, re, time, threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOK,"Accept":"application/vnd.github+json"}
BASE="https://api.github.com"
G="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph"
DATA=os.path.join(G,"data")
OUT=os.path.join(DATA,"trees.jsonl")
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

def get(path, tries=4, raw_mode=False):
    url=path if path.startswith("http") else BASE+path
    for i in range(tries):
        try:
            r=requests.get(url, headers=H, timeout=40)
            if r.status_code==404: return 404, None
            if r.status_code==200: return 200, (r.content if raw_mode else r.json())
            if r.status_code in (403,429):
                reset=int(r.headers.get("X-RateLimit-Reset",0))
                wait=max(20, reset-int(time.time())+5)
                print("rate limit sleep", wait, flush=True); time.sleep(min(wait,1200)); continue
        except Exception:
            pass
        time.sleep(1.5*(i+1))
    return 0, None

CORE=re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?", re.I)
def is_quant(r):
    t=" ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
    return bool(CORE.search(t))

R={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
cands=[r for r in R.values() if not r.get("fork") and is_quant(r)]
done={json.loads(l)["_key"] for l in open(OUT)} if os.path.exists(OUT) else set()
todo=[r for r in cands if r["full_name"] not in done]
print("candidates", len(cands), "todo", len(todo), flush=True)

def work(r):
    fn=r["full_name"]; br=r.get("branch") or "main"
    st,d=get("/repos/%s/git/trees/%s?recursive=1"%(fn,br))
    if st!=200 or not d:
        return None
    files=[t["path"] for t in d.get("tree",[]) if t.get("type")=="blob"]
    py=[f for f in files if f.endswith(".py")]
    strat=[f for f in py if re.search(r"strateg", f, re.I)]
    fact=[f for f in files if re.search(r"factor|alpha", f, re.I)]
    row={"_key":fn,"full_name":fn,"branch":br,"truncated":d.get("truncated",False),
         "nfiles":len(files),"npy":len(py),"strat_files":strat[:20],"factor_files":fact[:20],
         "py":py[:60]}
    with LOCK:
        with open(OUT,"a") as f: f.write(json.dumps(row,ensure_ascii=False)+"\n")
    return row

n=0
with ThreadPoolExecutor(max_workers=6) as ex:
    futs=[ex.submit(work,r) for r in todo]
    for fu in as_completed(futs):
        fu.result(); n+=1
        if n%100==0: print("done",n,"/",len(todo),flush=True)
print("trees done", flush=True)