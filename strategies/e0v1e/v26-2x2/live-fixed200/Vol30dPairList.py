"""
Vol30dPairList —— 按「过去 N 天 USDT 成交额」排名的币池（与回测口径一致）

为什么需要它：OKX 的 OHLCV volume 已经是「币本位」数量（ccxt 已把合约张数换算成币），
而 freqtrade 内置 VolumePairList 在 `ohlcv_volume_currency != "base"` 时直接把 volume
当成 quoteVolume 用；若强行设成 "base"，它又会再乘一次 contractSize（PEPE 的
contractSize 是 1e7），两种口径都会把低价币排到最前面。

本类自己算 `volume * close` 的 N 天合计（= USDT 成交额），与
research/fixed-stake-20 的每月滚动币池完全同口径。
"""

import logging
import time

from freqtrade.enums import CandleType
from freqtrade.plugins.pairlist.IPairList import IPairList

logger = logging.getLogger(__name__)


class Vol30dPairList(IPairList):
    def __init__(self, exchange, pairlistmanager, config, pairlistconfig, pairlist_pos):
        super().__init__(exchange, pairlistmanager, config, pairlistconfig, pairlist_pos)
        self._number_pairs = pairlistconfig.get("number_assets", 200)
        self._min_value = pairlistconfig.get("min_value", 0)
        self._lookback = int(pairlistconfig.get("lookback_period", 30))
        self._refresh = int(pairlistconfig.get("refresh_period", 86400))
        self._stake_currency = config["stake_currency"]
        self._candle_type = (
            CandleType.FUTURES
            if self._exchange.trading_mode.value in ("futures", "margin")
            else CandleType.SPOT
        )
        self._vol_cache: dict[str, float] = {}
        self._cache_ts = 0.0

    @property
    def needstickers(self) -> bool:
        return False

    def short_desc(self) -> str:
        return (
            f"{self.name} - top {self._number_pairs} by {self._lookback}d "
            f"{self._stake_currency} volume (min {self._min_value})"
        )

    def gen_pairlist(self, tickers) -> list[str]:
        markets = self._exchange.get_markets(
            quote_currencies=[self._stake_currency], tradable_only=True, active_only=True
        )
        return self.verify_blacklist(list(markets.keys()), logger.info)

    def _compute(self, pairlist: list[str]) -> dict[str, float]:
        since_ms = int((time.time() - (self._lookback + 3) * 86400) * 1000)
        pairs = [(p, "1d", self._candle_type) for p in pairlist]
        candles = self._exchange.refresh_ohlcv_with_cache(pairs, since_ms)
        out: dict[str, float] = {}
        for p in pairlist:
            df = candles.get((p, "1d", self._candle_type))
            if df is None or df.empty:
                out[p] = 0.0
                continue
            tail = df.tail(self._lookback)
            out[p] = float((tail["volume"] * tail["close"]).sum())
        return out

    def filter_pairlist(self, pairlist: list[str], tickers) -> list[str]:
        now = time.time()
        if not self._vol_cache or now - self._cache_ts > self._refresh:
            logger.info("Vol30dPairList: recomputing %dd volume for %d pairs", self._lookback, len(pairlist))
            self._vol_cache = self._compute(pairlist)
            self._cache_ts = now

        ranked = sorted(
            (p for p in pairlist if self._vol_cache.get(p, 0.0) >= self._min_value),
            key=lambda p: self._vol_cache.get(p, 0.0),
            reverse=True,
        )
        ranked = self.verify_blacklist(ranked, logger.info)
        top = ranked[: self._number_pairs]

        logger.info(
            "Vol30dPairList top10: %s",
            ", ".join(f"{p.split('/')[0]}={self._vol_cache.get(p, 0.0) / 1e6:.0f}M" for p in top[:10]),
        )
        if len(top) < self._number_pairs:
            logger.warning(
                "Vol30dPairList only produced %d pairs (asked %d)", len(top), self._number_pairs
            )
        return top
