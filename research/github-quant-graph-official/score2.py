import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
SRC = os.path.join(DATA, "src"); RD = os.path.join(DATA, "rd")

CLASS_RE = re.compile(r"^class\s+(\w+)\s*\(([^)]*)\)\s*:", re.M)
ENTRY_RE = re.compile(r"def\s+populate_entry_trend")
COND_RE = re.compile(r"&\s*\(|&\s*\w+\s*[<>]|\bif\s+.+(&|>|<)")
IND_RE = re.compile(r"ta\.\w+\(|talib\.\w+\(|qtpylib\.\w+\(|\.rolling\(|\.ewm\(")
PARAM_RE = re.compile(r"IntParameter|DecimalParameter|CategoricalParameter|BooleanParameter")
RISK_RE = re.compile(r"stoploss\s*=|custom_stake_amount|minimal_roi|calc_position_size")
BT_HINT = re.compile(r"backtest-result|backtest[-_ ]?result|回测结果|backtest_result", re.I)
DATA_SRC = re.compile(r"binance|okx|bybit|kucoin|ftx|huobi|coinex|gate\.io|bitget|mexc|data\.binance\.vision", re.I)
TR_RE = re.compile(r"20\d\d-\d\d-\d\d|20\d\d/\d\d/\d\d|\d{8}-\d{8}")
FEE_RE = re.compile(r"fee|手续费|commission", re.I)
PAIR_RE = re.compile(r"USDT")
CURVE_RE = re.compile(r"equity|drawdown|plot-profit|profit_abs|trades?\.(csv|json)", re.I)
PNL_HINT = re.compile(r"\d+(\.\d+)?\s*%|profit|收益率|收益", re.I)

trees = {}
for line in open(os.path.join(DATA, "trees.jsonl"), encoding="utf-8"):
    try: t = json.loads(line)
    except Exception: continue
    trees[t["full_name"]] = t

code = {}
p = os.path.join(DATA, "code.jsonl")
if os.path.exists(p):
    for line in open(p, encoding="utf-8"):
        try: r = json.loads(line)
        except Exception: continue
        code[r["_key"]] = r

out_s, out_r = [], []
for fn, t in trees.items():
    d = os.path.join(SRC, fn.replace("/", "__"))
    if not os.path.isdir(d): continue
    texts = {}
    for f in os.listdir(d):
        try: texts[f] = open(os.path.join(d, f), encoding="utf-8", errors="ignore").read()
        except Exception: pass
    rp = os.path.join(RD, fn.replace("/", "__") + ".md")
    readme = open(rp, encoding="utf-8", errors="ignore").read() if os.path.exists(rp) else ""

    params = any("Parameter" in x for x in texts.values())
    deps = bool(re.search(r"requirements\.txt|pip install|pyproject|setup\.py|conda", readme, re.I))
    src = bool(DATA_SRC.search(readme))
    tr = bool(TR_RE.search(readme))
    fee = bool(FEE_RE.search(readme))
    pairs = bool(PAIR_RE.search(readme))
    curve = bool(CURVE_RE.search(readme))
    bt_hint = bool(BT_HINT.search(readme))
    pnl_hint = bool(PNL_HINT.search(readme))

    rep = 0
    rep += 25 if bt_hint else (5 if pnl_hint else 0)   # 无根目录清单，先按 README 提示
    rep += 15 if params else 0
    rep += 10 if (src and tr) else 0
    rep += 10 if deps else 0

    rows = []
    for f, txt in texts.items():
        if "populate_entry_trend" not in txt and "IStrategy" not in txt: continue
        for m in CLASS_RE.finditer(txt):
            name, bases = m.group(1), m.group(2)
            if "Strategy" not in bases: continue
            body = txt[m.start(): m.start() + 80000]
            clar = 0
            clar += 8 if (ENTRY_RE.search(body) and COND_RE.search(body)) else (4 if ENTRY_RE.search(body) else 0)
            clar += 5 if IND_RE.search(body) else 0
            clar += 4 if PARAM_RE.search(body) else 0
            clar += 3 if RISK_RE.search(body) else 0
            res = 0
            res += 6 if (tr or bt_hint) else 0
            res += 4 if pairs else 0
            res += 4 if fee else 0
            res += 6 if (curve or bt_hint) else 0
            rows.append({"repo": fn, "file": f, "cls": name, "rep": rep,
                         "clar": min(clar, 20), "res": min(res, 20),
                         "bt_hint": bt_hint, "params": params, "deps": deps,
                         "readme": bool(readme), "npy": t.get("npy") or 0})
    out_r.append({"repo": fn, "npy": t.get("npy") or 0, "nstrat": len(rows), "rep": rep,
                  "bt_hint": bt_hint, "params": params, "deps": deps, "readme": bool(readme),
                  "clin": max([r["clar"] + r["res"] for r in rows], default=0)})
    out_s.extend(rows)

def dump(p, rows):
    with open(os.path.join(DATA, p), "w", encoding="utf-8") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")

dump("scores_repo.jsonl", out_r)
dump("scores_strat.jsonl", out_s)
print("repos", len(out_r), "strategies", len(out_s))
