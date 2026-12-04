import base64, json, os, threading, time, requests
from concurrent.futures import ThreadPoolExecutor, as_completed
ROOT=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(ROOT,"data")
TOKEN=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json","User-Agent":"crawler"}
LOCK=threading.Lock(); C={"n":0}
repos=sorted({json.loads(l)["repo"] for l in open(os.path.join(DATA,"scores_strat.jsonl"))})
done=set()
p=os.path.join(DATA,"roots.jsonl")
if os.path.exists(p):
    for l in open(p):
        try: done.add(json.loads(l)["_key"])
        except Exception: pass
todo=[r for r in repos if r not in done]
print("repos",len(repos),"todo",len(todo),flush=True)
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
def one(fn):
    j=gh("https://api.github.com/repos/%s/contents/"%fn)
    items=[]
    if isinstance(j,list):
        items=[{"name":i.get("name"),"type":i.get("type"),"size":i.get("size")} for i in j]
    with LOCK:
        with open(p,"a",encoding="utf-8") as f:
            f.write(json.dumps({"_key":fn,"items":items},ensure_ascii=False)+"\n")
        C["n"]+=1
        if C["n"]%25==0: print("done",C["n"],flush=True)
with ThreadPoolExecutor(max_workers=8) as ex:
    for fu in as_completed([ex.submit(one,r) for r in todo]):
        try: fu.result()
        except Exception: pass
print("FINISHED",C,flush=True)
