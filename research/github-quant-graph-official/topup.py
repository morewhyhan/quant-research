"""Backfill repos whose strategy list was truncated at the 80-entry cap."""
import json, os, sys, hashlib, shutil, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline as P

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "data", "topup.jsonl")

def full(rec):
    fn = rec["_key"]
    d = os.path.join(P.WORK, "t_" + hashlib.md5(fn.encode()).hexdigest()[:10])
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(P.WORK, exist_ok=True)
    url = "https://x-access-token:%s@github.com/%s.git" % (P.TOK, fn)
    r = P.sh(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", url, d], timeout=300)
    if r.returncode != 0:
        names = P.tar_fetch(fn, d)
        if names is None:
            shutil.rmtree(d, ignore_errors=True)
            return {"_key": fn, "err": "clone failed", "strats": []}
    else:
        P.sh(["git", "-C", d, "sparse-checkout", "set", "--no-cone", "*.py"], timeout=120)
        P.sh(["git", "-C", d, "checkout", "-q"], timeout=300)
    pys = []
    for dp, _, fns in os.walk(d):
        if ".git" in dp:
            continue
        for f in fns:
            if f.endswith(".py"):
                pys.append(os.path.relpath(os.path.join(dp, f), d))
    local = {os.path.basename(p)[:-3] for p in pys}
    seen = set()
    out = {"strats": [], "frags": [], "samples": [], "facts": [], "syntax": 0}
    for rel in pys:
        try:
            src = open(os.path.join(d, rel), encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        P.analyse(src, rel, local, seen, out)
    shutil.rmtree(d, ignore_errors=True)
    return {"_key": fn, "pystr": len(pys), "nstrat": len(out["strats"]),
            "strats": out["strats"], "samples": out["samples"], "facts": out["facts"]}

def main():
    rows = [json.loads(l) for l in open(os.path.join(BASE, "data", "classified.jsonl"), encoding="utf-8")]
    targets = [r for r in rows if len(r.get("strats") or []) >= 80]
    done = set()
    if os.path.exists(OUT):
        done = {json.loads(l)["_key"] for l in open(OUT, encoding="utf-8")}
    targets = [r for r in targets if r["_key"] not in done]
    print("to backfill:", len(targets), flush=True)
    with open(OUT, "a", encoding="utf-8") as f:
        for r in targets:
            res = full(r)
            f.write(json.dumps(res, ensure_ascii=False) + "\n"); f.flush()
            print("%-50s py=%-4d strat=%d %s" % (r["_key"][:50], res.get("pystr", 0), res.get("nstrat", 0), res.get("err", "")), flush=True)

if __name__ == "__main__":
    main()
