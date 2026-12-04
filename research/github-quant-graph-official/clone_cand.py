import json, os, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
OUT = "/mnt/d/gh-strategies-tmp"
os.makedirs(OUT, exist_ok=True)

def cand_list():
    out = []
    for line in open(os.path.join(DATA, "trees.jsonl"), encoding="utf-8"):
        try: t = json.loads(line)
        except Exception: continue
        if t.get("strat_files") or t.get("factor_files") or (t.get("npine") or 0) > 0 or (t.get("nmql") or 0) > 0:
            out.append(t["full_name"])
    return out

def strip(d):
    g = os.path.join(d, ".git")
    if os.path.isdir(g):
        shutil.rmtree(g, ignore_errors=True)

cand = cand_list()
print("candidates", len(cand), flush=True)

def one(fn):
    d = os.path.join(OUT, fn.replace("/", "__"))
    if os.path.isdir(d) and os.listdir(d):
        strip(d)
        return "skip"
    url = "https://github.com/%s.git" % fn
    cmd = ["git", "clone", "--depth", "1", "--single-branch", "--filter=blob:limit=512k",
           "--quiet", url, d]
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=300, env=env)
    except Exception:
        shutil.rmtree(d, ignore_errors=True)
        return "timeout " + fn
    if p.returncode != 0:
        shutil.rmtree(d, ignore_errors=True)
        return "fail " + fn
    strip(d)
    return "ok"

ok = fail = skip = 0
with ThreadPoolExecutor(max_workers=6) as ex:
    for i, r in enumerate(ex.map(one, cand)):
        if r == "ok": ok += 1
        elif r == "skip": skip += 1
        else:
            fail += 1
            if fail <= 40: print(r, flush=True)
        if (i + 1) % 50 == 0:
            print("done", i + 1, "ok", ok, "skip", skip, "fail", fail, flush=True)
print("TOTAL ok", ok, "skip", skip, "fail", fail, flush=True)
