import json, re
KW = re.compile(r"(freqtrade|strategy|strategies|backtest|quant|alpha|factor|trading|trader|bot|crypto|binance|okx|bybit|kucoin|kline|ohlcv|signal|indicator|hyperopt|grid|arbitrage|market.?making|sniper|mev)", re.I)
best = {}
with open("data/repos.jsonl", encoding="utf-8") as f:
    for line in f:
        try: r = json.loads(line)
        except Exception: continue
        if r.get("fork"): continue
        fn = r.get("full_name")
        if not fn: continue
        blob = " ".join([fn, r.get("desc") or "", " ".join(r.get("topics") or [])])
        if not KW.search(blob): continue
        sc = (r.get("stars") or 0)
        if fn not in best or sc > best[fn]: best[fn] = sc
print("priority repos", len(best))
with open("data/priority.txt", "w", encoding="utf-8") as f:
    for fn, s in sorted(best.items(), key=lambda x: -x[1]):
        f.write("%s\n" % fn)
