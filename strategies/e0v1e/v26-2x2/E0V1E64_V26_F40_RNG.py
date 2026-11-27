"""F40 + a market-context entry gate (BTC position inside its 24h range).

The signal-level study found that shorting right after a broad market dump is
the one gate that is consistently negative across 2024/2025/2026: when BTC sits
in the bottom 20% of its own 24h range, the short fills are worse on average.
Everything else is inherited unchanged from the locked F40 build.
"""

from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class E0V1E64_V26_F40_RNG(E0V1E64_V26_F40_FINAL):
    btc_rng24_min = 0.20
    atr_pct_min = 0.0

    def populate_indicators(self, dataframe, metadata):
        dataframe = super().populate_indicators(dataframe, metadata)
        btc = self.dp.get_pair_dataframe(pair="BTC/USDT:USDT", timeframe=self.timeframe)
        btc = btc.sort_values("date").set_index("date")
        hi = btc["high"].rolling(288, min_periods=288).max()
        lo = btc["low"].rolling(288, min_periods=288).min()
        rng = (btc["close"] - lo) / (hi - lo).replace(0.0, None)
        # Only the previous completed BTC candle is visible at entry.
        dataframe["btc_rng24"] = dataframe["date"].map(rng.shift(1))
        if "atr" in dataframe.columns:
            dataframe["atr_pct"] = dataframe["atr"] / dataframe["close"]
        return dataframe

    def populate_entry_trend(self, dataframe, metadata):
        dataframe = super().populate_entry_trend(dataframe, metadata)
        block = dataframe["btc_rng24"].isna() | (dataframe["btc_rng24"] < self.btc_rng24_min)
        if self.atr_pct_min > 0 and "atr_pct" in dataframe.columns:
            block = block | (dataframe["atr_pct"] < self.atr_pct_min)
        dataframe.loc[block & dataframe["enter_short"].eq(1), "enter_short"] = 0
        dataframe.loc[block & dataframe["enter_long"].eq(1), "enter_long"] = 0
        return dataframe
