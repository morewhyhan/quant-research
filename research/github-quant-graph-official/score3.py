import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(ROOT, "data")
SRC = os.path.join(DATA, "src"); RD = os.path.join(DATA, "rd")

roots = {}
for l in open(os.path.join(DATA, "roots.jsonl"), encoding="utf-8"):
    r = json.loads(l); roots[r["_key"]] = r["items"]
bt = {}
p = os.path.join(DATA, "bt.jsonl")
if os.path.exists(p):
    for l in open(p, encoding="utf-8"):
        r = json.loads(l); bt[r["repo"]] = r
strats = [json.loads(l) for l in open(os.path.join(DATA, "scores_strat.jsonl"), encoding="utf-8")]

IND_RE = re.compile(r"(ta\.[A-Za-z_]+|talib\.[A-Za-z_]+|qtpylib\.[A-Za-z_]+|freqtrade\.indicators)")
ENTRY_RE = re.compile(r"def\s+populate_entry_trend")
COND_RE = re.compile(r"&\s*\(|&\s*\w+\s*[<>]")
DATA_SRC = re.compile(r"binance|okx|bybit|kucoin|huobi|gate\.io|bitget|mexc|data\.binance", re.I)
TR_RE = re.compile(r"20\d\d-\d\d-\d\d|20\d\d/\d\d/\d\d|\d{8}-\d{8}")
FEE_RE = re.compile(r"fee|手续费|commission", re.I)
CURVE_RE = re.compile(r"equity|drawdown|profit_abs|trades?\.(csv|json)")
PNL_RE = re.compile(r"\d+(\.\d+)?\s*%|profit")

rows = []
for s in strats:
    fn, f, cls = s["repo"], s["file"], s["cls"]
    items = roots.get(fn) or []
    names = [i.get("name") or "" for i in items]
    b = bt.get(fn) or {}
    bfiles = b.get("bt") or []
    bj = any(x.endswith(".json") for x in bfiles)
    rp = os.path.join(RD, fn.replace("/", "__") + ".md")
    readme = open(rp, encoding="utf-8", errors="ignore").read() if os.path.exists(rp) else ""
    deps = any(n.lower() in ("requirements.txt", "pyproject.toml", "pipfile", "environment.yml", "setup.py") for n in names)
    srcok = bool(DATA_SRC.search(readme)); trok = bool(TR_RE.search(readme))
    fee = bool(FEE_RE.search(readme)); curve = bool(CURVE_RE.search(readme))
    pnl = bool(PNL_RE.search(readme))
    code = ""
    fp = os.path.join(SRC, fn.replace("/", "__"), f)
    if os.path.exists(fp):
        code = open(fp, encoding="utf-8", errors="ignore").read()
    inds = sorted(set(IND_RE.findall(code)))
    has_params = s["params"] or any(n.lower().endswith(".json") for n in names)
    rep = 0
    rep += 25 if bj else (15 if bfiles else (5 if pnl else 0))
    rep += 15 if has_params else 0
    rep += 10 if (srcok and trok) else 0
    rep += 10 if deps else 0
    clar = s["clar"]
    if ENTRY_RE.search(code) and not COND_RE.search(code): clar = max(0, clar - 4)
    res = 0
    res += 6 if (trok or bfiles) else 0
    res += 4 if (re.search(r"USDT", readme) or "pair" in readme.lower()) else 0
    res += 4 if fee else 0
    res += 6 if (curve or bfiles) else 0
    rows.append({"repo": fn, "file": f, "cls": cls, "rep": rep, "clar": clar, "res": res,
                 "tot": rep + clar + res, "bt_json": bj, "bt_files": len(bfiles),
                 "deps": deps, "params": has_params, "src": srcok, "tr": trok,
                 "inds": inds[:8], "readme": bool(readme),
                 "has_entry": bool(ENTRY_RE.search(code)), "code_len": len(code)})

# dedupe: same class name + same indicator set -> keep best score
best = {}
for r in rows:
    key = (r["cls"].lower(), tuple(r["inds"]))
    if key not in best or r["tot"] > best[key]["tot"]:
        best[key] = r
rows = sorted(best.values(), key=lambda r: (-r["tot"], -r["rep"], r["repo"]))
with open(os.path.join(DATA, "final.json"), "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False)
print("final rows", len(rows))
for r in rows[:12]:
    print(r["tot"], r["rep"], r["clar"], r["res"], r["repo"], r["cls"])
