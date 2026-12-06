import ast, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

WORK = "/tmp/pilot"

REPOS = [
    ("freqtrade/freqtrade-strategies", "完整"),
    ("davidzr/freqtrade-strategies", "完整"),
    ("ACodePorter/freqtrade-future", "完整"),
    ("TrickBaker/freqtrade-repos", "完整"),
    ("14790897/freqtrade-strategy", "完整"),
    ("stash86/freqtrade-strategies", "完整"),
    ("iterativv/NostalgiaForInfinity", "完整"),
    ("keithorange/HUGE_FreqTrade_Strategy_Collection", "完整"),
    ("freqtrade-cn/freq-docker-ubuntu24", "完整-样例"),
    ("vaskosmihaylov/nfi-custom-strategies", "片段"),
    ("jmrichardson/tuneta", "工具"),
    ("cloudQuant/backtrader", "平台"),
    ("freqtrade/freqtrade", "平台"),
    ("keithorange/PatternPy", "工具-因子"),
    ("yli188/WorldQuant_alpha101_code", "因子"),
    ("pAulseperformance/awesome-pinescript", "非Python"),
]

STDLIB = set(sys.stdlib_module_names)
KNOWN = set("freqtrade ccxt pandas numpy talib ta technical qtpylib scipy sklearn matplotlib plotly requests aiohttp jsonschema sqlalchemy ft_pandas_ta pandas_ta tensorflow torch xgboost lightgbm statsmodels seaborn telegram fastapi flask django yaml dateutil pytz joblib numba pywt hmmlearn cvxpy arch openpyxl pytest".split())

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=300)

def clone(fn):
    d = os.path.join(WORK, fn.replace("/", "__"))
    if os.path.isdir(d) and os.listdir(d):
        return d, "cached"
    os.makedirs(WORK, exist_ok=True)
    try:
        r = sh(["git", "clone", "-q", "--depth", "1", "https://github.com/%s.git" % fn, d])
    except subprocess.TimeoutExpired:
        return None, "clone timeout"
    if r.returncode != 0:
        return None, (r.stderr or "")[-160:]
    return d, "ok"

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

def analyse_file(path, local):
    try:
        src = open(path, encoding="utf-8", errors="ignore").read()
        tree = ast.parse(src)
    except SyntaxError:
        return {"err": "syntax"}
    except Exception as e:
        return {"err": type(e).__name__}
    classes = []
    funcs = [n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    nparam = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and (getattr(n.func, "id", "") or getattr(n.func, "attr", "")).endswith("Parameter"))
    for n in tree.body:
        if not isinstance(n, ast.ClassDef): continue
        bases = [getattr(b, "id", None) or getattr(b, "attr", None) or "?" for b in n.bases]
        meths = sorted(m.name for m in n.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)))
        classes.append({"cls": n.name, "bases": bases, "meths": meths})
    imps = imports_of(tree)
    unresolved = sorted(m for m in imps if m not in STDLIB and m not in KNOWN and m not in local)
    return {"classes": classes, "funcs": funcs, "nparam": nparam, "unresolved": unresolved, "lines": len(src.splitlines())}

def classify(item):
    fn, expect = item
    d, st = clone(fn)
    if not d:
        return {"repo": fn, "expect": expect, "verdict": "下载失败", "note": st}
    local = local_modules(d)
    files, nbt = [], 0
    for dp, dn, fns in os.walk(d):
        if ".git" in dp: continue
        for f in fns:
            if f.endswith(".py"):
                files.append(os.path.join(dp, f))
            if re.search(r"backtest-result.*\.(json|zip)$", f):
                nbt += 1
    strats, frags, factors, bad, syn = [], [], [], [], 0
    for p in files:
        info = analyse_file(p, local)
        rel = os.path.relpath(p, d)
        if info.get("err"):
            if info["err"] == "syntax": syn += 1
            continue
        if info["unresolved"]: bad.append((rel, info["unresolved"][:4]))
        for c in info["classes"]:
            base = any(b in ("IStrategy", "Strategy", "IStrategyBase") for b in c["bases"])
            has_entry = "populate_entry_trend" in c["meths"]
            has_ind = "populate_indicators" in c["meths"]
            has_exit = ("populate_exit_trend" in c["meths"]) or ("custom_exit" in c["meths"])
            if base or (has_entry and has_ind):
                if has_entry and has_ind and has_exit:
                    strats.append({"file": rel, "cls": c["cls"], "params": info["nparam"]})
                else:
                    miss = [x for x, ok in (("indicators", has_ind), ("entry", has_entry), ("exit", has_exit)) if not ok]
                    frags.append({"file": rel, "cls": c["cls"], "missing": miss})
        if len(info["funcs"]) >= 5:
            factors.append({"file": rel, "nfunc": len(info["funcs"])})
    if strats: verdict = "完整策略"
    elif frags: verdict = "片段"
    elif factors: verdict = "因子"
    else: verdict = "非策略"
    return {"repo": fn, "expect": expect, "verdict": verdict, "npy": len(files), "syntax_err": syn,
            "nstrat": len(strats), "strats": strats[:5], "nfrag": len(frags), "frags": frags[:3],
            "nfact": len(factors), "backtest": nbt, "bad": bad[:3], "note": st}

res = []
with ThreadPoolExecutor(max_workers=6) as ex:
    for r in ex.map(classify, REPOS):
        res.append(r)
        print("%-46s expect=%-9s got=%-6s npy=%-4s strat=%-3s frag=%-3s bt=%s" % (r["repo"], r["expect"], r["verdict"], r.get("npy"), r.get("nstrat"), r.get("nfrag"), r.get("backtest")), flush=True)

json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n== 与预期不一致 ==")
for r in res:
    if r["verdict"] != r["expect"]:
        print("DIFF", r["repo"], "| expect", r["expect"], "got", r["verdict"], "|", r.get("note"), "| strats", [s["cls"] for s in r.get("strats") or []], "| frags", r.get("frags"))

