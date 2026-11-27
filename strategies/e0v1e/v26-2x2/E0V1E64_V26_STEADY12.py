"""Locked strategy, steady-state sizing: a constant fraction of current equity,
no floor, hard cap per trade.

stake = min(equity * 0.12 * vol_multiplier * range_multiplier, equity * 0.60)

Risk per trade is the same on trade #1 and trade #1000, so the account never
runs the "full stake at the start, small stake later" curve that made early
drawdowns twice as deep.  Non-crypto OKX instruments are refused (CryptoOnlyMixin).
"""
from crypto_only_common import CryptoOnlyMixin
from stake_cap_common import StakeCapMixin
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class E0V1E64_V26_STEADY12(CryptoOnlyMixin, StakeCapMixin, E0V1E64_V26_F40_FINAL):
    stake_fraction = 0.12
    stake_floor = 0.0
    stake_cap_ratio = 0.60
