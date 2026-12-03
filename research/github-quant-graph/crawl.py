#!/usr/bin/env python3
"""Crawl GitHub star/fork graph from a seed repo: layers of people+repos, clone READMEs.

Stages:
  seed                  seed repo + layer-1 users (stargazers + forks)
  repos   --layer N     repos of layer-N users
  profiles --layer N    profile blobs of layer-N users (separate: slow endpoint)
  expand  --layer N     star/fork lists of layer-N repos -> layer-(N+1) users
  readme  --layer N     README.md of layer-N repos
All cached in data/*.jsonl, resumable, threaded.
"""
import argparse, json, os, re, sys, time, threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

TOK = open(os.path.expanduser("~/.gh_token")).read().strip()
H = {"Authorization": "Bearer " + TOK, "Accept": "application/vnd.github+json"}
BASE = "https://api.github.com"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
RM = os.path.join(ROOT, "readmes")
os.makedirs(DATA, exist_ok=True); os.makedirs(RM, exist_ok=True)
SEED = "davidzr/freqtrade-strategies"
LOCK = threading.Lock()

QUANT = re.compile(r"freqtrade|backtest|trading|trade|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|signal|indicator|bot\\b|price|ohlc", re.I)

def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)

def get(path, tries=3, raw=False, timeout=30):
    url = path if path.startswith("http") else BASE + path
    for i in range(tries):
        try:
            r = requests.get(url, headers=H, timeout=timeout)
            if r.status_code == 404: return 404, None
            if r.status_code == 200: return 200, (r.content if raw else r.json())
            if r.status_code in (403, 429):
                rem = r.headers.get("X-RateLimit-Remaining")
                if rem == "0" or "rate limit" in r.text.lower():
                    reset = int(r.headers.get("X-RateLimit-Reset", 0))
                    wait = max(20, reset - int(time.time()) + 5)
                    log("rate limit, sleeping %ds" % min(wait, 1200))
                    time.sleep(min(wait, 1200)); continue
                time.sleep(5)
        except Exception as e:
            if i == tries - 1: log("giveup", type(e).__name__, path[:70])
        time.sleep(1.5 * (i + 1))
    return 0, None

def read_jsonl(name):
    p = os.path.join(DATA, name); out = {}
    if os.path.exists(p):
        with open(p) as f:
            for line in f:
                line = line.strip()
                if not line: continue
                d = json.loads(line); out[d["_key"]] = d
    return out

def append_jsonl(name, rows):
    if not rows: return
    with LOCK:
        with open(os.path.join(DATA, name), "a") as f:
            for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")

def paginate(path, cap=10):
    """Return list of items, or None if the first page failed (so callers can retry later)."""
    page = 1; out = []
    while page <= cap:
        sep = "&" if "?" in path else "?"
        st, d = get("%s%spage=%d&per_page=100" % (path, sep, page), tries=4)
        if page == 1 and st == 0: return None
        if st != 200 or not d: break
        items = d if isinstance(d, list) else (d.get("items") or [])
        if not items: break
        out.extend(items)
        if len(items) < 100: break
        page += 1
    return out

def save_users(users, layer, edge):
    rows = []
    for u in users:
        if not isinstance(u, dict) or "login" not in u: continue
        rows.append({"_key": u["login"], "login": u["login"], "id": u.get("id"),
                     "type": u.get("type"), "layer": layer, "via": edge})
    append_jsonl("users.jsonl", rows)

def repo_row(r, owner, layer):
    return {"_key": r["full_name"], "full_name": r["full_name"], "owner": owner,
            "stars": r.get("stargazers_count"), "forks": r.get("forks_count"),
            "lang": r.get("language"), "desc": r.get("description"), "fork": r.get("fork"),
            "size": r.get("size"), "branch": r.get("default_branch"),
            "updated": r.get("pushed_at"), "topics": r.get("topics", []), "layer": layer}

def stage_seed():
    st, d = get("/repos/" + SEED)
    if st != 200: log("seed failed", st); return
    append_jsonl("repos.jsonl", [repo_row(d, d["owner"]["login"], 0) | {"layer": 0}])
    log("seed:", d["stargazers_count"], "stars,", d["forks_count"], "forks")
    stars = paginate("/repos/%s/stargazers" % SEED, cap=40)
    log("stargazers:", len(stars)); save_users(stars, 1, "star:" + SEED)
    forks = paginate("/repos/%s/forks" % SEED, cap=40)
    log("forks:", len(forks)); save_users([f.get("owner") for f in forks], 1, "fork:" + SEED)

def stage_repos(layer, threads=8):
    users = [u for u in read_jsonl("users.jsonl").values() if u.get("layer") == layer]
    done = read_jsonl("repos.jsonl")
    have = set(r.get("owner") for r in done.values())
    todo = [u["login"] for u in users if u["login"] not in have]
    log("layer", layer, "users:", len(users), "todo:", len(todo))
    cnt = [0]
    def work(login):
        rows = [repo_row(r, login, layer) for r in paginate("/users/%s/repos?type=owner&sort=pushed" % login, cap=10)]
        append_jsonl("repos.jsonl", rows)
        with LOCK:
            cnt[0] += 1
            if cnt[0] % 25 == 0: log("repos users done:", cnt[0], "/", len(todo))
        return len(rows)
    with ThreadPoolExecutor(max_workers=threads) as ex:
        futs = [ex.submit(work, l) for l in todo]
        total = sum(f.result() for f in as_completed(futs))
    log("repos stage done, rows:", total)

def stage_profiles(layer, threads=8):
    users = [u for u in read_jsonl("users.jsonl").values() if u.get("layer") == layer]
    done = set(read_jsonl("users_prof.jsonl").keys())
    todo = [u["login"] for u in users if u["login"] not in done]
    log("layer", layer, "profiles todo:", len(todo))
    def work(login):
        st, p = get("/users/%s" % login, tries=2)
        if st == 200 and p:
            append_jsonl("users_prof.jsonl", [{"_key": login, "login": login, "name": p.get("name"),
                "company": p.get("company"), "bio": p.get("bio"), "blog": p.get("blog"),
                "location": p.get("location"), "followers": p.get("followers"),
                "public_repos": p.get("public_repos"), "created_at": p.get("created_at")}])
    with ThreadPoolExecutor(max_workers=threads) as ex:
        list(as_completed([ex.submit(work, l) for l in todo]))
    log("profiles done")

def relevant(r):
    if r.get("fork"): return False
    txt = " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
    return bool(QUANT.search(txt))

def stage_expand(layer, threads=6, min_stars=0, max_repos=0):
    repos = [r for r in read_jsonl("repos.jsonl").values() if r.get("layer") == layer and relevant(r)]
    repos = [r for r in repos if (r.get("stars") or 0) >= min_stars]
    repos.sort(key=lambda r: -(r.get("stars") or 0))
    if max_repos: repos = repos[:max_repos]
    done = read_jsonl("edges.jsonl")
    todo = [r for r in repos if ("s:" + r["full_name"]) not in done or ("f:" + r["full_name"]) not in done]
    log("layer", layer, "relevant repos:", len(repos), "todo:", len(todo))
    cnt = [0]
    def work(r):
        fn = r["full_name"]
        if ("s:" + fn) not in done:
            us = paginate("/repos/%s/stargazers" % fn, cap=10)
            if us is not None:
                save_users(us, layer + 1, "star:" + fn)
                append_jsonl("edges.jsonl", [{"_key": "s:" + fn, "repo": fn, "kind": "star", "n": len(us)}])
        if ("f:" + fn) not in done:
            fs = paginate("/repos/%s/forks" % fn, cap=10)
            if fs is not None:
                save_users([x.get("owner") for x in fs], layer + 1, "fork:" + fn)
                append_jsonl("edges.jsonl", [{"_key": "f:" + fn, "repo": fn, "kind": "fork", "n": len(fs)}])
        with LOCK:
            cnt[0] += 1
            if cnt[0] % 20 == 0: log("expand", cnt[0], "/", len(todo))
    with ThreadPoolExecutor(max_workers=threads) as ex:
        list(as_completed([ex.submit(work, r) for r in todo]))
    log("expand stage done")

def stage_readme(layer, threads=8, limit=None, all_repos=False):
    repos = [r for r in read_jsonl("repos.jsonl").values() if r.get("layer") == layer]
    if not all_repos:
        repos = [r for r in repos if relevant(r) and (r.get("stars") or 0) >= 1]
    repos.sort(key=lambda x: -(x.get("stars") or 0))
    done = read_jsonl("readme.jsonl")
    todo = [r for r in repos if r["full_name"] not in done]
    if limit: todo = todo[:limit]
    log("layer", layer, "readme todo:", len(todo))
    cnt = [0]
    def work(r):
        fn = r["full_name"]; d = os.path.join(RM, fn.replace("/", "__"))
        os.makedirs(d, exist_ok=True); got = None
        for cand in ["README.md", "readme.md", "Readme.md", "README.rst", "README", "README.txt"]:
            st, content = get("https://raw.githubusercontent.com/%s/%s/%s" % (fn, r.get("branch") or "main", cand), raw=True)
            if st == 200 and content:
                with open(os.path.join(d, "README.md"), "wb") as f: f.write(content)
                got = cand; break
        append_jsonl("readme.jsonl", [{"_key": fn, "full_name": fn, "file": got,
                                      "owner": r.get("owner"), "layer": layer, "stars": r.get("stars")}])
        with LOCK:
            cnt[0] += 1
            if cnt[0] % 50 == 0: log("readme", cnt[0], "/", len(todo))
    with ThreadPoolExecutor(max_workers=threads) as ex:
        list(as_completed([ex.submit(work, r) for r in todo]))
    log("readme stage done")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=["seed", "repos", "profiles", "expand", "readme"])
    ap.add_argument("--layer", type=int, default=1)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--threads", type=int, default=0)
    ap.add_argument("--min-stars", type=int, default=0)
    ap.add_argument("--max-repos", type=int, default=0)
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    th = a.threads or 0
    if a.stage == "seed": stage_seed()
    elif a.stage == "repos": stage_repos(a.layer, th or 8)
    elif a.stage == "profiles": stage_profiles(a.layer, th or 8)
    elif a.stage == "expand": stage_expand(a.layer, th or 6, a.min_stars, a.max_repos)
    elif a.stage == "readme": stage_readme(a.layer, th or 8, a.limit or None, a.all)