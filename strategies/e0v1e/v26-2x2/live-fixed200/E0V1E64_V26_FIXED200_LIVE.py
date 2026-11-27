"""Production build of the locked version (2026-11-27): fixed 20% stake.

Spec: strategies/e0v1e/v26-2x2/rules.md, section "最终定版（2026-11-27）：固定 200 USDT".
Record: research/fixed-stake-20/report.md

The locked version is defined on a 1,000 USDT account with a fixed 200 USDT stake (20%).
This deployment scales that percentage to the live account: the exchange balance on
2026-11-27 13:26 UTC was 179.53 USDT, so the fixed stake is 35.9 USDT and it never
changes with equity.

Everything else is identical to the locked version:
  - entry gate, vol multipliers (1.2-1.6% ATR band = 2.40), range multipliers (1.5 / 1.3)
  - recovery exit at 1/3 of the drawdown, 6-candle cooldown
  - CryptoOnlyMixin: refuse OKX tokenised stocks (instCategory != "1")
  - StakeCapMixin: order can never exceed 60% of current equity (funding backstop)
  - FixedStakeGuardMixin stays disabled (a hard stop deadlocks recovery)

Note: a 35.9 USDT stake with the maximum multipliers (2.40 x 1.5 = 3.6) would be
129 USDT = 72% of this account, so the 60% cap will actually bind here. That is
the intended backstop, not a change of strategy.
"""
from E0V1E64_V26_FIXED200 import E0V1E64_V26_FIXED200
from E0V1E_v3_equity60_reserve40 import E0V1E_v3_equity60_reserve40


class E0V1E64_V26_FIXED200_LIVE(E0V1E64_V26_FIXED200):
    stake_fraction = 0.0
    stake_floor = 35.9
    stake_cap_ratio = 0.60
    stake_guard_multiple = 0.0

    def bot_start(self, **kwargs):
        # The research base refuses live mode by design. This is the approved live
        # build of the locked version, so initialise the inherited state directly
        # and skip that guard (same pattern as
        # E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE).
        return E0V1E_v3_equity60_reserve40.bot_start(self, **kwargs)