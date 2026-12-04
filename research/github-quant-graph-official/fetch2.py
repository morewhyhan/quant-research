import base64, json, os, threading, time, requests
from concurrent.futures import ThreadPoolExecutor, as_completed
ROOT=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(ROOT,"data"); SRC=os.path.join(DATA,"src")
TOKEN=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOKEN,"Accept":"application/vnd.github+json","User-Agent":"crawler"}
LOCK=threading.Lock(); C={"n":0,"got":0}
need=json.load(open(os.path.join(DATA,"need2.json")))
print("todo repos",len(need),flush=True)
def gh(url):
    for i in range(5):
        try:
            r=requests.get(url,headers=H,timeout=30)
            if r.status_code==200: return r.json()
            if r.status_code==404: return None
            if r.status_code==403: time.sleep(45); continue
        except Exception: pass
        time.sleep(2+2*i)
    return False
def one(item):
    fn=item["repo"]; d=os.path.join(SRC,fn.replace("/","__")); os.makedirs(d,exist_ok=True)
    g=0
    for f in item["files"]:
        j=gh("https://api.github.com/repos/%s/contents/%s"%(fn,f))
        if isinstance(j,dict) and j.get("content"):
            txt=base64.b64decode(j["content"]).decode("utf-8","ignore")
            open(os.path.join(d,f.replace("/","__")),"w",encoding="utf-8").write(txt[:120000]); g+=1
    with LOCK:
        C["n"]+=1; C["got"]+=g
        if C["n"]%50==0: print("done",C["n"],"files",C["got"],flush=True)
with ThreadPoolExecutor(max_workers=8) as ex:
    futs=[ex.submit(one,i) for i in need]
    for fu in as_completed(futs):
        try: fu.result()
        except Exception: pass
print("FINISHED",C,flush=True)
