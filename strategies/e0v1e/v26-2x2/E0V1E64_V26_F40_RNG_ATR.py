"""F40 + BTC 24h-range gate + quiet-market gate (both from the signal study)."""

from E0V1E64_V26_F40_RNG import E0V1E64_V26_F40_RNG


class E0V1E64_V26_F40_RNG_ATR(E0V1E64_V26_F40_RNG):
    atr_pct_min = 0.0064
