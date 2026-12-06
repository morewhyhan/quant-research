import ast, hashlib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

WORK = "/tmp/pilot"
HERE = os.path.dirname(os.path.abspath(__file__))

REPOS = [
    ("freqtrade/freqtrade-strategies", "完整"),
    ("davidzr/freqtrade-strategies", "完整"),
    ("ACodePorter/freqtrade-future", "完整"),
    ("TrickBaker/freqtrade-repos", "完整"),
    ("14790897/freqtrade-strategy", "完整"),
    ("stash86/freqtrade-strategies", "完整"),
    ("iterativv/NostalgiaForInfinity", "完整"),
    ("keithorange/HUGE_FreqTrade_Strategy_Collection", "完整"),
    ("freqtrade-cn/freq-docker-ubuntu24", "样例"),
    ("vaskosmihaylov/nfi-custom-strategies", "完整"),
    ("jmrichardson/tuneta", "工具"),
    ("cloudQuant/backtrader", "平台"),
    ("freqtrade/freqtrade", "平台"),
    ("keithorange/PatternPy", "因子"),
    ("yli188/WorldQuant_alpha101_code", "因子"),
    ("pAulseperformance/awesome-pinescript", "非Python"),
    ("stash86/freqtrade-strategies-archive", "未知"),
]

STDLIB = set(sys.stdlib_module_names)
KNOWN = set("freqtrade ccxt pandas numpy talib ta technical qtpylib scipy sklearn matplotlib plotly requests aiohttp jsonschema sqlalchemy ft_pandas_ta pandas_ta tensorflow torch xgboost lightgbm statsmodels seaborn telegram fastapi flask django yaml dateutil pytz joblib numba pywt hmmlearn cvxpy arch openpyxl pytest".split())
OHLCV = {"df", "dataframe", "df_", "data", "ohlcv", "candles", "prices", "series", "close", "high", "low", "open", "volume", "candle", "bars", "source", "price"}
SAMPLE_NAMES = {"samplestrategy", "teststrategy", "dummystrategy", "exampletrendstrategy", "strategy"}

def sh(cmd, timeout=420):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)

def clone(fn):
    d = os.path.join(WORK, fn.replace("/", "__"))
    if os.path.isdir(d) and os.listdir(d):
        return d, "cached"
    os.makedirs(WORK, exist_ok=True)
    for attempt in range(2):
        try:
            r = sh(["git", "clone", "-q", "--depth", "1", "https://github.com/%s.git" % fn, d])
        except subprocess.TimeoutExpired:
            subprocess.run(["rm", "-rf", d])
            continue
        if r.returncode == 0:
            return d, "ok"
        subprocess.run(["rm", "-rf", d])
    return None, "clone failed/timeout"

def local_modules(root):
    mods = set()
    for dp, dn, fn in os.walk(root):
        if ".git" in dp: continue
        for f in fn:
            if f.endswith(".py"):
                rel = os.path.relpath(os.path.join(dp, f), root)
                mods.add(rel[:-3].replace(os.sep, "."))
                mods.add(os.path.basename(rel)[:-3])
    return mods

def imports_of(tree):
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names: out.add(a.name.split(".")[0])
        elif isinstance(n, ast.ImportFrom):
            if n.level: continue
            if n.module: out.add(n.module.split(".")[0])
    return out

def is_fixture(rel, clsname):
    low = rel.lower()
    if any(s in low for s in ("/test/", "/tests/", "test_data", "/examples/", "/example/", "/docs/", "/doc/")):
        return True
    return clsname.lower() in SAMPLE_NAMES

def factor_like(tree):
    funcs = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    if len(funcs) < 5: return 0
    good = 0
    for f in funcs:
        args = [a.arg.lower() for a in f.args.args]
        takes_data = any(a in OHLCV or a.startswith("df") or a in ("o", "h", "l", "c", "v") for a in args)
        returns = any(isinstance(n, ast.Return) and n.value is not None for n in ast.walk(f))
        if takes_data and returns: good += 1
    has_cli = any(isinstance(n, ast.If) for n in tree.body) or "argparse" in [m.id if isinstance(m, ast.Name) else "" for m in []]
    imps = imports_of(tree)
    if imps & {"ccxt", "freqtrade", "requests", "aiohttp", "argparse", "click", "typer"}:
        return 0
    return good if good >= 5 else 0

def analyse(path, local):
    try:
        src = open(path, encoding="utf-8", errors="ignore").read()
        tree = ast.parse(src)
    except SyntaxError:
        return {"err": "syntax"}
    except Exception as e:
        return {"err": type(e).__name__}
    classes = []
    nparam = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and (getattr(n.func, "id", "") or getattr(n.func, "attr", "")).endswith("Parameter"))
    for n in tree.body:
        if not isinstance(n, ast.ClassDef): continue
        bases = [getattr(b, "id", None) or getattr(b, "attr", None) or "?" for b in n.bases]
        meths = sorted(m.name for m in n.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)))
        classes.append({"cls": n.name, "bases": bases, "meths": meths})
    imps = imports_of(tree)
    unresolved = sorted(m for m in imps if m not in STDLIB and m not in KNOWN and m not in local)
    return {"classes": classes, "nparam": nparam, "unresolved": unresolved,
            "factor": factor_like(tree), "sha": hashlib.sha256(src.encode("utf-8", "ignore")).hexdigest()[:16],
            "lines": len(src.splitlines())}

def classify(item):
    fn, expect = item
    d, st = clone(fn)
    if not d:
        return {"repo": fn, "expect": expect, "verdict": "下载失败", "note": st}
    local = local_modules(d)
    strats, frags, samples, factors, bad, syn, nbt = [], [], [], [], [], 0, 0
    seen = set()
    for dp, dn, fns in os.walk(d):
        if ".git" in dp: continue
        for f in fns:
            if not f.endswith(".py"): continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, d)
            if re.search(r"backtest-result.*\.(json|zip)$", f): nbt += 1
            info = analyse(p, local)
            if info.get("err"):
                if info["err"] == "syntax": syn += 1
                continue
            if info["unresolved"]: bad.append((rel, info["unresolved"][:4]))
            for c in info["classes"]:
                base = any(b in ("IStrategy", "Strategy", "IStrategyBase") for b in c["bases"])
                he = "populate_entry_trend" in c["meths"]
                hi = "populate_indicators" in c["meths"]
                hx = ("populate_exit_trend" in c["meths"]) or ("custom_exit" in c["meths"])
                if not (base or (he and hi)): continue
                key = info["sha"] + "|" + c["cls"]
                if key in seen: continue
                seen.add(key)
                row = {"file": rel, "cls": c["cls"], "params": info["nparam"], "missing": [x for x, ok in (("indicators", hi), ("entry", he), ("exit", hx)) if not ok]}
                if is_fixture(rel, c["cls"]):
                    samples.append(row)
                elif he and hi and hx:
                    strats.append(row)
                else:
                    frags.append(row)
            if info["factor"] and not info["classes"]:
                factors.append({"file": rel, "nfunc": info["factor"]})
    if strats: verdict = "完整策略"
    elif frags: verdict = "片段"
    elif samples: verdict = "样例"
    elif factors: verdict = "因子"
    else: verdict = "非策略"
    return {"repo": fn, "expect": expect, "verdict": verdict, "npy": None, "syntax_err": syn,
            "nstrat": len(strats), "strats": strats[:5], "nfrag": len(frags), "frags": frags[:3],
            "nsample": len(samples), "samples": samples[:3], "nfact": len(factors), "facts": factors[:3],
            "backtest": nbt, "bad": bad[:3], "note": st}

res = []
with ThreadPoolExecutor(max_workers=6) as ex:
    for r in ex.map(classify, REPOS):
        res.append(r)
        print("%-46s expect=%-9s got=%-6s strat=%-4s frag=%-4s samp=%-3s fact=%-3s bt=%s" % (
            r["repo"], r["expect"], r["verdict"], r.get("nstrat"), r.get("nfrag"), r.get("nsample"), r.get("nfact"), r.get("backtest")), flush=True)

json.dump(res, open(os.path.join(HERE, "results2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print()
print("== 不一致 ==")
for r in res:
    if r["verdict"] != r["expect"] and r["expect"] != "未知":
        print("DIFF", r["repo"], r["expect"], "->", r["verdict"], "|", r.get("note"),
              "| strat", [s["cls"] for s in r.get("strats") or []][:3], "| fact", [f["file"] for f in r.get("facts") or []][:2])
