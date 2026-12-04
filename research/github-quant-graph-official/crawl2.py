#!/usr/bin/env python3
"""Crawl the official freqtrade repos: all stars + forks, 3 layers, strategy/factor focus.

Stages (each resumable; caches in data/):
  seed            stargazers + forks of the two official repos -> users (layer 1)
  repos --layer N public repos of users at layer N -> repos
  expand --layer N stargazers + forks of quant repos at layer N -> users (layer N+1)
  verify          git tree + a few .py files -> strategy / factor flags
  readme          README of strategy / factor repos (raw.githubusercontent, no API quota)
  report          build report.md
"""
import argparse, json, os, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
os.makedirs(DATA, exist_ok=True)

TOKEN_PATH = os.path.expanduser("~/.gh_token")
TOKEN = open(TOKEN_PATH).read().strip()
H = {"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json", "User-Agent": "graph-crawler"}
BASE = "https://api.github.com"

SEEDS = ["freqtrade/freqtrade", "freqtrade/freqtrade-strategies"]

QUANT = re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrage|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?|pinescript|pine script", re.I)
STRAT = re.compile(r"IStrategy|populate_indicators|populate_entry_trend|populate_exit_trend|class\s+\w*Strategy", re.I)
FACTOR = re.compile(r"(^|[/_.-])factors?([/_.-]|$)|alphalens|alpha_?101|alpha_?factor|worldquant|multi_?factor", re.I)

LOCK = threading.Lock()
REQ = {"n": 0}

def log(*a):
    print(time.strftime("[%H:%M:%S]"), *a, flush=True)

def _read(name):
    p = os.path.join(DATA, name)
    out = []
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except Exception:
                    pass
    return out

def load_map(name, key="_key"):
    m = {}
    for r in _read(name):
        m[r.get(key)] = r
    return m

def append(name, row):
    with LOCK:
        with open(os.path.join(DATA, name), "a") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

def gh(path, tries=5, timeout=40):
    url = path if path.startswith("http") else BASE + path
    for i in range(tries):
        try:
            r = requests.get(url, headers=H, timeout=timeout)
            REQ["n"] += 1
            if r.status_code == 404:
                return 404, None
            if r.status_code == 200:
                return 200, r.json()
            if r.status_code in (403, 429):
                reset = int(r.headers.get("X-RateLimit-Reset", 0) or 0)
                wait = max(30, min(reset - int(time.time()) + 5, 1800))
                log("rate limited, sleep %ds" % wait)
                time.sleep(wait)
                continue
            time.sleep(2 * (i + 1))
        except Exception as e:
            time.sleep(2 * (i + 1))
    return 0, None

def paginate(path, cap=60, per_page=100):
    """Yield items of a list endpoint. Returns None if the first page fails."""
    out = []
    for page in range(1, cap + 1):
        sep = "&" if "?" in path else "?"
        st, d = gh("%s%sper_page=%d&page=%d" % (path, sep, per_page, page))
        if st != 200 or not isinstance(d, list):
            if page == 1:
                return None
            break
        out.extend(d)
        if len(d) < per_page:
            break
    return out

def paginate_iter(path, cap=60, per_page=100):
    """Yield items page by page so a killed run keeps what it already fetched."""
    for page in range(1, cap + 1):
        sep = "&" if "?" in path else "?"
        st, d = 0, None
        for attempt in range(3):
            st, d = gh("%s%sper_page=%d&page=%d" % (path, sep, per_page, page))
            if st == 200 and isinstance(d, list):
                break
            time.sleep(3 * (attempt + 1))
        if st != 200 or not isinstance(d, list):
            log("page fail", path, "page", page, "status", st)
            return
        log("page", page, "items", len(d), "req", REQ["n"])
        for it in d:
            yield it
        if len(d) < per_page:
            return

def login_of(u):
    return (u.get("login") or (u.get("owner") or {}).get("login") or "").strip()

def user_row(login, layer, via, src):
    return {"_key": login, "login": login, "layer": layer, "via": via, "src": src}

def quantish(r):
    t = " ".join([r.get("full_name", ""), r.get("desc") or "", " ".join(r.get("topics") or [])])
    return bool(QUANT.search(t))

def repo_row(r, owner, layer):
    return {"_key": r["full_name"], "full_name": r["full_name"], "owner": owner, "layer": layer,
            "stars": r.get("stargazers_count"), "forks": r.get("forks_count"),
            "fork": r.get("fork"), "archived": r.get("archived"),
            "lang": r.get("language"), "desc": r.get("description"),
            "topics": r.get("topics") or [], "branch": r.get("default_branch"),
            "pushed": r.get("pushed_at"), "size": r.get("size"),
            "parent": (r.get("parent") or {}).get("full_name") if r.get("fork") else None}

def stage_seed():
    have = load_map("users.jsonl")
    for fn in SEEDS:
        # star lists are 404 on REST, totalCount 0 on GraphQL and 404 on HTML since 2026;
        # only forks are enumerable. Record what we could not get.
        append("meta.jsonl", {"_key": fn, "star_list": "unavailable(404 REST / totalCount=0 GraphQL / 404 HTML)",
                              "forks": None})
        for kind, label in (("forks", "fork"),):
            n = tot = 0
            for u in paginate_iter("/repos/%s/%s" % (fn, kind), cap=800):
                tot += 1
                login = login_of(u)
                if not login or login in have:
                    continue
                have[login] = user_row(login, 1, label, fn)
                append("users.jsonl", have[login])
                n += 1
                if n % 1000 == 0:
                    log("seed", fn, "seen", tot, "new", n, "req", REQ["n"])
            log("seed", fn, kind, "got", tot, "new", n)
    log("seed done, total users", len(load_map("users.jsonl")))

def stage_repos(layer):
    users = [u for u in _read("users.jsonl") if u.get("layer") == layer]
    done = {r["owner"] for r in _read("repos.jsonl") if r.get("layer") == layer}
    done |= set(load_map("repos_done.jsonl").keys())
    todo = [u["login"] for u in users if u["login"] not in done]
    log("repos layer", layer, "users", len(users), "todo", len(todo))

    def work(login):
        items = paginate("/users/%s/repos?type=owner&sort=pushed" % login, cap=10)
        if items is None:
            append("repos_fail.jsonl", {"_key": login, "layer": layer})
            return 0
        for r in items:
            append("repos.jsonl", repo_row(r, login, layer))
        append("repos_done.jsonl", {"_key": login, "layer": layer, "n": len(items)})
        return len(items)

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(work, lg) for lg in todo]
        for i, fu in enumerate(as_completed(futs)):
            try:
                fu.result()
            except Exception:
                pass
            if (i + 1) % 500 == 0:
                log("repos layer", layer, i + 1, "/", len(todo), "requests", REQ["n"])

def stage_expand(layer, min_stars=2, max_repos=4000):
    repos = [r for r in _read("repos.jsonl") if r.get("layer") == layer and not r.get("fork") and quantish(r)]
    repos = [r for r in repos if (r.get("stars") or 0) >= min_stars]
    repos.sort(key=lambda r: -(r.get("stars") or 0))
    repos = repos[:max_repos]
    edges = load_map("edges.jsonl")
    todo = [r for r in repos if r["full_name"] not in edges]
    log("expand layer", layer, "quant repos", len(repos), "todo", len(todo))
    have = load_map("users.jsonl")

    def work(r):
        fn = r["full_name"]
        got = 0
        for kind, label in (("forks", "fork"),):
            items = paginate("/repos/%s/%s" % (fn, kind), cap=20)
            if items is None:
                return None
            for u in items:
                login = login_of(u)
                if login and login not in have:
                    have[login] = user_row(login, layer + 1, label, fn)
                    append("users.jsonl", have[login])
            got += len(items)
        append("edges.jsonl", {"_key": fn, "full_name": fn, "layer": layer, "n": got,
                               "stars": r.get("stars"), "quant": True})
        return got

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(work, r) for r in todo]
        for i, fu in enumerate(as_completed(futs)):
            try:
                fu.result()
            except Exception:
                pass
            if (i + 1) % 100 == 0:
                log("expand layer", layer, i + 1, "/", len(todo), "requests", REQ["n"])

def stage_verify(limit=0):
    repos = [r for r in _read("repos.jsonl") if not r.get("fork") and quantish(r)]
    trees = load_map("trees.jsonl")
    todo = [r for r in repos if r["full_name"] not in trees]
    if limit:
        todo = todo[:limit]
    log("verify todo", len(todo))

    def work(r):
        fn = r["full_name"]; br = r.get("branch") or "main"
        st, d = gh("/repos/%s/git/trees/%s?recursive=1" % (fn, br))
        if st != 200 or not isinstance(d, dict):
            append("treefail.jsonl", {"_key": fn, "status": st})
            return
        files = [t["path"] for t in d.get("tree", []) if t.get("type") == "blob"]
        py = [f for f in files if f.endswith(".py")]
        row = {"_key": fn, "full_name": fn, "nfiles": len(files), "npy": len(py),
               "npine": sum(1 for f in files if f.endswith(".pine")),
               "nmql": sum(1 for f in files if f.endswith((".mq4", ".mq5", ".mqh"))),
               "nipynb": sum(1 for f in files if f.endswith(".ipynb")),
               "strat_files": [f for f in py if re.search(r"strateg|signal|entries", f, re.I)][:20],
               "factor_files": [f for f in files if FACTOR.search(f)][:20],
               "py": py[:80]}
        append("trees.jsonl", row)

    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(work, r) for r in todo]
        for i, fu in enumerate(as_completed(futs)):
            try:
                fu.result()
            except Exception:
                pass
            if (i + 1) % 200 == 0:
                log("verify", i + 1, "/", len(todo), "requests", REQ["n"])

def branch_map():
    p = os.path.join(DATA, "branches.json")
    if os.path.exists(p):
        try: return json.load(open(p))
        except Exception: pass
    m = {}
    for line in open(os.path.join(DATA, "repos.jsonl"), encoding="utf-8"):
        try: d = json.loads(line)
        except Exception: continue
        fn = d.get("full_name"); br = d.get("branch")
        if fn and br: m[fn] = br
    json.dump(m, open(p, "w"))
    return m

def stage_code():
    trees = load_map("trees.jsonl")
    done = load_map("code.jsonl")
    todo = [t for fn, t in trees.items() if fn not in done and (t.get("npy") or 0) > 0]
    log("code todo", len(todo))

    def fetch(fn, br, path):
        url = "https://raw.githubusercontent.com/%s/%s/%s" % (fn, br, path)
        for i in range(3):
            try:
                r = requests.get(url, timeout=30, headers={"User-Agent": "crawler"})
                if r.status_code == 200:
                    return r.text
                if r.status_code == 404:
                    return ""
            except Exception:
                pass
            time.sleep(1 + i)
        return ""

    repomap = branch_map()
    def work(t):
        fn = t["full_name"]; br = (repomap.get(fn) or {}).get("branch") or "main"
        pick = list(t.get("strat_files") or [])[:2] + [f for f in (t.get("py") or []) if f not in (t.get("strat_files") or [])][:2]
        blob = "\n".join(fetch(fn, br, f)[:20000] for f in pick[:3])
        append("code.jsonl", {"_key": fn, "full_name": fn, "is_strategy": bool(STRAT.search(blob)),
                              "has_factor": bool(FACTOR.search(blob)) or bool(t.get("factor_files"))})

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(work, t) for t in todo]
        for i, fu in enumerate(as_completed(futs)):
            try:
                fu.result()
            except Exception:
                pass
            if (i + 1) % 200 == 0:
                log("code", i + 1, "/", len(todo))

def stage_readme():
    trees = load_map("trees.jsonl"); code = load_map("code.jsonl")
    repos = branch_map()
    want = []
    for fn, t in trees.items():
        c = code.get(fn) or {}
        if c.get("is_strategy") or c.get("has_factor") or (t.get("npine") or 0) > 0 or (t.get("nmql") or 0) > 0:
            want.append(fn)
    done = load_map("readme.jsonl")
    todo = [fn for fn in want if fn not in done]
    log("readme todo", len(todo), "of", len(want))

    def work(fn):
        br = repos.get(fn) or "main"
        for name in ("README.md", "readme.md", "README.rst", "README.txt", "README"):
            url = "https://raw.githubusercontent.com/%s/%s/%s" % (fn, br, name)
            for i in range(3):
                try:
                    r = requests.get(url, timeout=30, headers={"User-Agent": "crawler"})
                    if r.status_code == 200:
                        d = os.path.join(ROOT, "readmes", fn.replace("/", "__"))
                        os.makedirs(d, exist_ok=True)
                        open(os.path.join(d, "README.md"), "w").write(r.text[:80000])
                        append("readme.jsonl", {"_key": fn, "full_name": fn, "file": name, "chars": len(r.text)})
                        return
                    if r.status_code == 404:
                        break
                except Exception:
                    pass
                time.sleep(1 + i)
        append("readme.jsonl", {"_key": fn, "full_name": fn, "file": None, "chars": 0})

    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(work, fn) for fn in todo]
        for i, fu in enumerate(as_completed(futs)):
            try:
                fu.result()
            except Exception:
                pass

def run_all():
    stage_seed()
    for layer in (1, 2):
        stage_repos(layer)
        stage_expand(layer)
    stage_repos(3)
    stage_verify()
    stage_code()
    stage_readme()
    os.system("%s %s" % (sys.executable, os.path.join(ROOT, "gen_md2.py")))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["seed", "repos", "expand", "verify", "code", "readme", "all"])
    ap.add_argument("--layer", type=int, default=1)
    ap.add_argument("--min-stars", type=int, default=2)
    ap.add_argument("--max-repos", type=int, default=4000)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    t0 = time.time()
    if a.stage == "seed":
        stage_seed()
    elif a.stage == "repos":
        stage_repos(a.layer)
    elif a.stage == "expand":
        stage_expand(a.layer, a.min_stars, a.max_repos)
    elif a.stage == "verify":
        stage_verify(a.limit)
    elif a.stage == "code":
        stage_code()
    elif a.stage == "readme":
        stage_readme()
    else:
        run_all()
    log("done in %.0fs, requests %d" % (time.time() - t0, REQ["n"]))
