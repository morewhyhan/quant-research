#!/usr/bin/env python3
"""Second tree pass: extension histogram + strict strategy/factor file detection."""
import json, os, re, time, threading, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOK,"Accept":"application/vnd.github+json"}
G="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/github-quant-graph"
DATA=os.path.join(G,"data")
OUT=os.path.join(DATA,"trees2.jsonl")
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

def get(path, tries=4):
    for i in range(tries):
        try:
            r=requests.get("https://api.github.com"+path, headers=H, timeout=40)
            if r.status_code==404: return None
            if r.status_code==200: return r.json()
            if r.status_code in (403,429):
                reset=int(r.headers.get("X-RateLimit-Reset",0))
                time.sleep(max(20, min(reset-int(time.time())+5, 900))); continue
        except Exception: pass
        time.sleep(1.5*(i+1))
    return None

CORE=re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?", re.I)
def txt(r): return " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
R={}
for r in raw("repos.jsonl"): R.setdefault(r["full_name"], r)
quant=[r for r in R.values() if not r.get("fork") and CORE.search(txt(r))]
done={json.loads(l)["_key"] for l in open(OUT)} if os.path.exists(OUT) else set()
todo=[r for r in quant if r["full_name"] not in done]
print("todo", len(todo), flush=True)

PINE=(".pine",); MQL=(".mq4",".mq5",".mqh");
STRATFILE=re.compile(r"strateg|signal_|signals\.py|entries|freqai|hyperopt", re.I)
FACTFILE=re.compile(r"(^|[/_.-])factors?([/_.-]|$)|alphalens|alpha_?factor|alpha101|alpha_101|feature_?store", re.I)

def work(r):
    fn=r["full_name"]; br=r.get("branch") or "main"
    d=get("/repos/%s/git/trees/%s?recursive=1"%(fn,br))
    if not d: return None
    files=[t["path"] for t in d.get("tree",[]) if t.get("type")=="blob"]
    ext=collections.Counter(os.path.splitext(f)[1].lower() for f in files)
    row={"_key":fn,"nfiles":len(files),
         "npy":ext.get(".py",0),"npine":ext.get(".pine",0),
         "nmql":sum(ext.get(e,0) for e in MQL),"nipynb":ext.get(".ipynb",0),
         "strat_files":[f for f in files if f.endswith(".py") and STRATFILE.search(f)][:15],
         "factor_files":[f for f in files if FACTFILE.search(f)][:15],
         "py":[f for f in files if f.endswith(".py")][:80]}
    with LOCK:
        with open(OUT,"a") as f: f.write(json.dumps(row,ensure_ascii=False)+"\n")

n=0
with ThreadPoolExecutor(max_workers=6) as ex:
    futs=[ex.submit(work,r) for r in todo]
    for fu in as_completed(futs):
        fu.result(); n+=1
        if n%150==0: print("done",n,"/",len(todo),flush=True)
print("ok", flush=True)