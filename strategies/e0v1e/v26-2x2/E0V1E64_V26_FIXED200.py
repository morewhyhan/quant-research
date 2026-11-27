"""LOCKED 2026-11-27: fixed absolute stake, replenished on every trade.

stake = 200 USDT (20% of the 1000 USDT starting capital) x vol multiplier x range multiplier

The amount never scales with equity: after a loss the next trade still risks the
same 200 USDT, so P&L is additive and a 20% loss on the stake is recovered by a
20% gain on the stake (no geometric drag).  When equity grows, 200 becomes a
smaller share of the account, so risk per trade decays monotonically instead of
switching gears.

The only thing that can shrink the order is StakeCapMixin (60% of current equity):
that is the backstop that guarantees a trade can always be funded.  It binds only
below ~333 USDT of equity, which never happened in the 2025-2026 backtests
(lowest equity 965).

FixedStakeGuardMixin (stop trading below N x stake) is kept for completeness but
shipped DISABLED: a hard stop deadlocks recovery, and the 60% cap already does the
job.  Backtests were run with the guard at 3.0 and it never triggered, so the
recorded results are identical to this setting.
"""
from crypto_only_common import CryptoOnlyMixin
from stake_cap_common import StakeCapMixin
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class FixedStakeGuardMixin:
    """Optional hard stop: refuse new entries below N x fixed stake (0 = disabled)."""

    stake_guard_multiple = 0.0

    def confirm_trade_entry(self, pair, order_type, amount, rate, time_in_force,
                            current_time, entry_tag, side, **kwargs):
        if not super().confirm_trade_entry(pair, order_type, amount, rate, time_in_force,
                                           current_time, entry_tag, side, **kwargs):
            return False
        if self.stake_guard_multiple <= 0:
            return True
        equity = self.wallets.get_total_stake_amount()
        if equity < self.stake_floor * self.stake_guard_multiple:
            self.logger.warning(
                "Refusing entry: equity %.2f < %.2f (guard %.1fx fixed stake)",
                equity, self.stake_floor * self.stake_guard_multiple,
                self.stake_guard_multiple)
            return False
        return True


class E0V1E64_V26_FIXED200(FixedStakeGuardMixin, CryptoOnlyMixin, StakeCapMixin,
                           E0V1E64_V26_F40_FINAL):
    stake_fraction = 0.0
    stake_floor = 200.0
    stake_cap_ratio = 0.60
    stake_guard_multiple = 0.0
