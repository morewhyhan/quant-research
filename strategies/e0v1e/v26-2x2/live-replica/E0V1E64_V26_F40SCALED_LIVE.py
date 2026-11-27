"""Personal production build: the validated F40 stack scaled to this account.

Differences vs research E0V1E64_V26_F40_FINAL:
  - stake_floor = this account's starting capital (288.74 USDT) instead of 1,000
  - final stake is capped at 99.3% of max_stake, leaving 0.7% for the 0.05% fee
    and for price drift between signal and fill (observed max drift was 0.03%).
    Without this cap every trade sized at 100% of available balance is rejected
    with "Insufficient funds".
Entry gate, vol/range multipliers, recovery 1/3 and the 6-candle cooldown are unchanged.
"""
from E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE import E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE
from frac_common import FloorFractionalStakeMixin
from vol_scale_common import VolScaledStakeMixin
from range_position_common import RangePositionStakeMixin


class E0V1E64_V26_F40SCALED_LIVE(RangePositionStakeMixin, VolScaledStakeMixin,
                                  FloorFractionalStakeMixin,
                                  E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE):
    stake_fraction = 0.40
    stake_floor = 288.74
    stake_cap_ratio = 0.993

    vol_scale = ((0.006, 0.55), (0.009, 0.85), (0.012, 1.00),
                 (0.016, 2.40), (0.020, 1.75), (9.9, 1.00))

    low_boost = 1.5
    high_boost = 1.3

    recovery_divisor = 3.0

    @property
    def protections(self):
        return [{"method": "CooldownPeriod", "stop_duration_candles": 6}]

    def custom_stake_amount(
        self, pair, current_time, current_rate, proposed_stake, min_stake,
        max_stake, leverage, entry_tag, side, **kwargs
    ):
        stake = super().custom_stake_amount(
            pair, current_time, current_rate, proposed_stake, min_stake,
            max_stake, leverage, entry_tag, side, **kwargs
        )
        if stake is None:
            return None
        if max_stake is not None and max_stake > 0:
            stake = min(stake, max_stake * self.stake_cap_ratio)
        if min_stake is not None and stake < min_stake:
            return None
        return stake
