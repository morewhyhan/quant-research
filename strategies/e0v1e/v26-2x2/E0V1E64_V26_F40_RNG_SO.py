"""F40 short-only + the BTC-24h-range gate (btc_rng24 >= 0.20)."""

from E0V1E64_V26_F40_RNG import E0V1E64_V26_F40_RNG


class E0V1E64_V26_F40_RNG_SO(E0V1E64_V26_F40_RNG):
    def populate_entry_trend(self, dataframe, metadata):
        dataframe = super().populate_entry_trend(dataframe, metadata)
        dataframe["enter_long"] = 0
        return dataframe
