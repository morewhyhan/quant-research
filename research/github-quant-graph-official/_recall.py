import json, os, re, time, requests
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(ROOT, "data")
TOKEN = open(os.path.expanduser("~/.gh_token")).read().strip()
H = {"Authorization": "Bearer " + TOKEN, "Accept": "application/vnd.github+json", "User-Agent": "crawler"}
QUANT = re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrage|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?|pinescript|pine script", re.I)

def get(url):
    for i in range(4):
        try:
            r = requests.get(url, headers=H, timeout=30)
            if r.status_code == 200: return r.json()
            if r.status_code in (403, 429): time.sleep(30); continue
            return None
        except Exception: pass
        time.sleep(2)
    return None

KNOWN = ["freqtrade/freqtrade-strategies","davidzr/freqtrade-strategies","iterativv/NostalgiaForInfinity",
  "keithorange/HUGE_FreqTrade_Strategy_Collection","14790897/my-strategies","TrickBaker/freqtrade-repos",
  "ACodePorter/freqtrade-future","stash86/freqtrade-strategies","iuvbio/freqtrade-strategies",
  "froggleston/freqtrade-strategy","hansen1018/freqtrade-strategies","jilongliao/freqtrade-strategies",
  "pAulseperformance/awesome-pinescript","jmrichardson/tuneta","GanymedeNil/freqtrade-strategies",
  "peter1591/freqtrade-strategies","sybrexsys/freqtrade-strategies","K1ndredzzz/Alpha-Q",
  "PiotrPawelw/freqtrademod","jinzheng8115/freqtrade-crypto-system","Roshan7869/algotrading",
  "nvmh0103/trading-bot","obseries/freqtrade-strategy-ichiv1","kowhi/Freqai-Strategy"]

def meta(fn):
    j = get("https://api.github.com/repos/" + fn)
    if not isinstance(j, dict): return {"full_name": fn, "err": True}
    return {"full_name": fn, "desc": j.get("description") or "", "topics": j.get("topics") or [], "fork": j.get("fork"), "size": j.get("size")}

known = []
with ThreadPoolExecutor(max_workers=6) as ex:
    for m in ex.map(meta, KNOWN):
        t = " ".join([m["full_name"], m.get("desc") or "", " ".join(m.get("topics") or [])])
        m["hit"] = bool(QUANT.search(t))
        known.append(m)
print("KNOWN repos", len(known), "matched", sum(1 for m in known if m["hit"]), flush=True)
for m in known:
    print(("OK  " if m["hit"] else "MISS"), m["full_name"], "|", (m.get("desc") or "")[:70], flush=True)

found = {}
for page in range(1, 4):
    j = get("https://api.github.com/search/code?q=populate_entry_trend+language:python&per_page=100&page=%d" % page)
    if not isinstance(j, dict): print("search fail page", page, flush=True); break
    for it in j.get("items") or []:
        found.setdefault(it["repository"]["full_name"], it["repository"].get("description") or "")
    print("search page", page, "unique repos", len(found), flush=True)
    time.sleep(7)
print("code-search repos", len(found), flush=True)
hit = miss = 0; misses = []
with ThreadPoolExecutor(max_workers=6) as ex:
    for m in ex.map(meta, list(found)):
        t = " ".join([m["full_name"], m.get("desc") or "", " ".join(m.get("topics") or [])])
        if QUANT.search(t): hit += 1
        else: miss += 1; misses.append((m["full_name"], (m.get("desc") or "")[:60]))
print("code-search recall on repo metadata: hit", hit, "miss", miss, flush=True)
for fn, d in misses[:40]: print("MISS", fn, "|", d, flush=True)
json.dump({"known": known, "search": {"hit": hit, "miss": miss, "misses": misses}}, open(os.path.join(DATA, "recall_test.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
