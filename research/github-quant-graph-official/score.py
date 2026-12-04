import json, os, re, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
CLONES = "/mnt/d/gh-strategies-tmp"

def load(p):
    d = {}
    fp = os.path.join(DATA, p)
    if not os.path.exists(fp): return d
    for line in open(fp, encoding="utf-8"):
        try: r = json.loads(line)
        except Exception: continue
        d[r.get("_key") or r.get("full_name")] = r
    return d

trees = load("trees.jsonl"); code = load("code.jsonl")

CLASS_RE = re.compile(r"^class\s+(\w+)\s*\(([^)]*)\)\s*:", re.M)
ENTRY_RE = re.compile(r"def\s+populate_entry_trend")
IND_RE = re.compile(r"ta\.\w+\(|talib\.\w+\(|qtpylib\.\w+\(|\.rolling\(|\.ewm\(")
PARAM_RE = re.compile(r"IntParameter|DecimalParameter|CategoricalParameter|BooleanParameter")
RISK_RE = re.compile(r"stoploss\s*=|custom_stake_amount|minimal_roi")
BT_JSON = re.compile(r"^backtest-result.*\.json$")
BT_OTHER = re.compile(r"^backtest-result.*\.(zip|pkl|html|log)$|^backtest-result")
DATA_SRC = re.compile(r"binance|okx|bybit|kucoin|ftx|huobi|coinex|gate\.io|bitget|mexc", re.I)
TR_RE = re.compile(r"\b(20\d\d)[-./]?(0[1-9]|1[0-2])?[-./]?(0[1-9]|[12]\d|3[01])?\b")
FEE_RE = re.compile(r"fee|手续费|commission", re.I)
PAIR_RE = re.compile(r"USDT|/USDT|BTC|ETH", re.I)
CURVE_RE = re.compile(r"equity|drawdown|cumulative|profit_abs|trades?\.(csv|json)|plot", re.I)

def read(p, n=200000):
    try:
        return open(p, encoding="utf-8", errors="ignore").read(n)
    except Exception:
        return ""

out_strat = []
out_repo = []

for fn, t in trees.items():
    d = os.path.join(CLONES, fn.replace("/", "__"))
    if not os.path.isdir(d): continue
    files = []
    for root, dirs, fs in os.walk(d):
        dirs[:] = [x for x in dirs if x != ".git"]
        for f in fs: files.append(os.path.relpath(os.path.join(root, f), d).replace("\\", "/"))
    low = [f.lower() for f in files]
    readme = ""
    for cand in ("README.md", "readme.md", "README.rst", "README.txt"):
        if cand in files:
            readme = read(os.path.join(d, cand)); break
    if not readme:
        for f in files:
            if f.lower().startswith("readme"):
                readme = read(os.path.join(d, f)); break

    has_bt_json = any(BT_JSON.match(os.path.basename(f)) for f in files)
    has_bt_other = any(BT_OTHER.match(os.path.basename(f)) for f in files)
    params = [f for f in files if f.lower().endswith(".json") and "params" in f.lower()]
    deps = any(os.path.basename(f).lower() in ("requirements.txt", "pyproject.toml", "pipfile", "environment.yml", "setup.py") for f in files)
    src = bool(DATA_SRC.search(readme))
    tr = bool(re.search(r"20\d\d-\d\d-\d\d|20\d\d/\d\d/\d\d|\d{8}-\d{8}", readme))
    fee = bool(FEE_RE.search(readme)) or any("fee" in f.lower() for f in files)
    pairs = bool(PAIR_RE.search(readme))
    curve = any(os.path.basename(f).lower() in ("backtest-result.json",) or "equity" in f.lower() or f.lower().endswith(("trades.csv", "trades.json")) for f in files)

    rep = 0
    rep += 25 if has_bt_json else (15 if has_bt_other else (5 if re.search(r"profit|收益|backtest", readme, re.I) else 0))
    rep += 15 if params else 0
    rep += 10 if (src and tr) else 0
    rep += 10 if deps else 0

    # strategy files
    pys = [f for f in files if f.endswith(".py")]
    strat_rows = []
    for f in pys:
        txt = read(os.path.join(d, f))
        if "populate_entry_trend" not in txt and "IStrategy" not in txt:
            continue
        for m in CLASS_RE.finditer(txt):
            name, bases = m.group(1), m.group(2)
            if "IStrategy" not in bases and "Strategy" not in bases:
                continue
            body = txt[m.start(): m.start() + 60000]
            clar = 0
            clar += 8 if ENTRY_RE.search(body) and re.search(r"&\s*\(|&\s*[a-z_]+\s*<|>\s*[a-z_]+", body) else (4 if ENTRY_RE.search(body) else 0)
            clar += 5 if IND_RE.search(body) else 0
            clar += 4 if PARAM_RE.search(body) else 0
            clar += 3 if RISK_RE.search(body) else 0
            res = 0
            res += 6 if (tr or has_bt_json) else 0
            res += 4 if pairs else 0
            res += 4 if fee else 0
            res += 6 if (curve or has_bt_other) else 0
            strat_rows.append({"repo": fn, "file": f, "cls": name, "rep": rep,
                               "clar": min(clar, 20), "res": min(res, 20),
                               "bt": bool(has_bt_json), "bt_any": bool(has_bt_other),
                               "params": bool(params), "deps": bool(deps),
                               "readme": bool(readme)})
    out_repo.append({"repo": fn, "nfiles": len(files), "nstrat": len(strat_rows),
                     "rep": rep, "bt": has_bt_json, "bt_any": has_bt_other,
                     "params": bool(params), "deps": deps, "readme_len": len(readme)})
    top = max([r["clar"] + r["res"] for r in strat_rows], default=0)
    out_strat.extend(strat_rows)
    print(fn, len(strat_rows), rep, top, flush=True)

def dump(p, rows):
    with open(os.path.join(DATA, p), "w", encoding="utf-8") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")

dump("scores_repo.jsonl", out_repo)
dump("scores_strat.jsonl", out_strat)
print("repos", len(out_repo), "strategies", len(out_strat))
