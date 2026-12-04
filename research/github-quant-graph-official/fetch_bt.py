import json, os, threading, time, requests
from concurrent.futures import ThreadPoolExecutor, as_completed
ROOT=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(ROOT,"data")
TOKEN=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json","User-Agent":"crawler"}
LOCK=threading.Lock()
roots={}
for l in open(os.path.join(DATA,"roots.jsonl")):
    r=json.loads(l); roots[r["_key"]]=r["items"]
def gh(url):
    for i in range(4):
        try:
            r=requests.get(url,headers=H,timeout=30)
            if r.status_code==200: return r.json()
            if r.status_code==404: return None
            if r.status_code==403: time.sleep(45); continue
        except Exception: pass
        time.sleep(2+2*i)
    return False
cands=[]
for fn,items in roots.items():
    names=[i["name"] for i in items]
    if "user_data" in names or any(x.startswith("backtest") for x in names):
        cands.append(fn)
print("todo",len(cands),flush=True)
def one(fn):
    out={"repo":fn,"ud":[],"bt":[]}
    j=gh("https://api.github.com/repos/%s/contents/user_data"%fn)
    if isinstance(j,list):
        out["ud"]=[i.get("name") for i in j]
        if any(x in out["ud"] for x in ("backtest_results","backtest-result")):
            b=gh("https://api.github.com/repos/%s/contents/user_data/backtest_results"%fn)
            if isinstance(b,list): out["bt"]=[i.get("name") for i in b][:50]
    with LOCK:
        with open(os.path.join(DATA,"bt.jsonl"),"a",encoding="utf-8") as f:
            f.write(json.dumps(out,ensure_ascii=False)+"\n")
    return out["bt"]
res=[]
with ThreadPoolExecutor(max_workers=8) as ex:
    for fu in as_completed([ex.submit(one,c) for c in cands]):
        try: res.append(fu.result())
        except Exception: pass
print("repos_with_bt_dir", sum(1 for r in res if r), "total", len(cands), flush=True)
