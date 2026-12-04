import base64, json, os, threading, time, requests
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
SRC = os.path.join(DATA, "src"); RD = os.path.join(DATA, "rd")
os.makedirs(SRC, exist_ok=True); os.makedirs(RD, exist_ok=True)
TOKEN = open(os.path.expanduser("~/.gh_token")).read().strip()
H = {"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json", "User-Agent": "crawler"}
LOCK = threading.Lock(); CNT = {"n": 0, "fail": 0}

def cand():
    out = []
    for line in open(os.path.join(DATA, "trees.jsonl"), encoding="utf-8"):
        try: t = json.loads(line)
        except Exception: continue
        if t.get("strat_files") or t.get("factor_files") or (t.get("npine") or 0) > 0 or (t.get("nmql") or 0) > 0:
            out.append(t)
    return out

def gh(url):
    for i in range(4):
        try:
            r = requests.get(url, headers=H, timeout=30)
            if r.status_code == 200: return r.json()
            if r.status_code == 404: return None
            if r.status_code == 403: time.sleep(60); continue
        except Exception: pass
        time.sleep(2 + 2 * i)
    return False

def one(t):
    fn = t["full_name"]; d = os.path.join(SRC, fn.replace("/", "__")); os.makedirs(d, exist_ok=True)
    picks = (list(t.get("strat_files") or [])[:1] + [f for f in (t.get("py") or []) if f not in (t.get("strat_files") or [])][:1])
    got = 0
    for f in picks:
        j = gh("https://api.github.com/repos/%s/contents/%s" % (fn, f))
        if isinstance(j, dict) and j.get("content"):
            txt = base64.b64decode(j["content"]).decode("utf-8", "ignore")
            open(os.path.join(d, f.replace("/", "__")), "w", encoding="utf-8").write(txt[:120000]); got += 1
    if not got:
        with LOCK: CNT["fail"] += 1
    with LOCK:
        CNT["n"] += 1
        if CNT["n"] % 50 == 0: print("done", CNT["n"], "fail", CNT["fail"], flush=True)

todo = [t for t in cand() if not (os.path.isdir(os.path.join(SRC, t["full_name"].replace("/", "__"))) and os.listdir(os.path.join(SRC, t["full_name"].replace("/", "__"))))]
print("todo", len(todo), flush=True)
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = [ex.submit(one, t) for t in todo]
    for fu in as_completed(futs):
        try: fu.result()
        except Exception: pass
print("FINISHED", CNT, flush=True)
