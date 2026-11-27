#!/usr/bin/env python3
"""
每月重建币池：按「过去 30 天 USDT 成交额」取前 200，写进 config.json 的 whitelist。

为什么不用 freqtrade 自带的 VolumePairList：
  OKX 的 OHLCV volume 已是币本位数量，内置 VolumePairList 在
  ohlcv_volume_currency != "base" 时直接拿 volume 当成交额（低价币排最前）；
  设成 "base" 又会再乘 contractSize（PEPE 的 contractSize = 1e7），同样离谱。
  这里自己算 volume * close，与回测口径完全一致。

用法（容器内）：
  docker exec freqtrade python3 /freqtrade/user_data/refresh_pool.py [--dry-run]
成功后需重启 freqtrade 让新白名单生效。
"""

import json
import os
import sys
import time
import shutil

import ccxt

CONFIG = "/freqtrade/user_data/config.json"
TOP_N = 200
LOOKBACK_DAYS = 30
MIN_QUOTE_VOL = 1_000_000
PROXY = os.environ.get("POOL_PROXY", "")


def main() -> int:
    dry = "--dry-run" in sys.argv
    ex = ccxt.okx({
        "options": {"defaultType": "swap"},
        "enableRateLimit": True,
        "timeout": 60000,
    })
    if PROXY:
        ex.proxies = {"http": PROXY, "https": PROXY}

    markets = ex.load_markets()
    pairs = []
    for sym, m in markets.items():
        if not m.get("swap") or not m.get("active"):
            continue
        if m.get("quote") != "USDT":
            continue
        cat = (m.get("info") or {}).get("instCategory")
        if cat is not None and str(cat) != "1":   # 1 = 加密, 3 = 股票/指数
            continue
        pairs.append(sym)
    print(f"candidates: {len(pairs)}")

    rows = []
    skipped = []
    for i, sym in enumerate(pairs):
        o = None
        for attempt in range(4):
            try:
                o = ex.fetch_ohlcv(sym, "1d", limit=LOOKBACK_DAYS + 2)
                break
            except Exception as e:
                if attempt == 3:
                    skipped.append((sym, type(e).__name__))
                else:
                    time.sleep(2 + 2 * attempt)
        if not o:
            continue
        o = o[-LOOKBACK_DAYS:]
        qv = sum(c[5] * c[4] for c in o)
        rows.append((sym, qv))
        if (i + 1) % 50 == 0:
            print(f"  {i + 1}/{len(pairs)}")

    if skipped:
        print(f"skipped after retries: {len(skipped)} -> {[s for s, _ in skipped][:10]}")
    rows.sort(key=lambda r: -r[1])
    top = [(s, v) for s, v in rows if v >= MIN_QUOTE_VOL][:TOP_N]
    print(f"qualified: {len(top)}  (requested {TOP_N})")
    for s, v in top[:15]:
        print(f"  {s:24s} {v/1e9:8.2f}B")

    if len(top) < 20:
        print("ABORT: too few pairs, keeping old whitelist")
        return 2

    whitelist = [s for s, _ in top]
    if dry:
        print("dry-run, config not touched")
        return 0

    cfg = json.load(open(CONFIG))
    shutil.copy(CONFIG, CONFIG + ".poolbak." + time.strftime("%Y%m%d_%H%M%S"))
    cfg["exchange"].pop("_ft_has_params", None)
    cfg["pairlists"] = [{"method": "StaticPairList"}]
    cfg["exchange"]["pair_whitelist"] = whitelist
    json.dump(cfg, open(CONFIG, "w"), indent=4, ensure_ascii=False)
    print(f"whitelist written: {len(whitelist)} pairs -> {CONFIG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
