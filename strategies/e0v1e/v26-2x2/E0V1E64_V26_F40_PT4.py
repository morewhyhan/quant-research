"""PT variant with a lockout: after a quick-take exit, no new entry for N minutes.

Why: with max_open_trades = 1 an early exit is also an early re-entry.  The
plain PT variant fired 488 quick takes (mean +1.70% each) but total P&L
collapsed because the freed slot kept taking worse marginal signals.
This variant keeps the slot empty for 60 / 240 minutes after a quick take,
so the exit rule can be judged without the re-entry confound.
"""
from E0V1E64_V26_F40_PT import QuickTakeMixin
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class LockoutMixin:
    quick_take_lockout_minutes = 240

    def __init__(self, config=None):
        super().__init__(config)
        self._qt_last = None

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        reason = super().custom_exit(pair, trade, current_time, current_rate,
                                     current_profit, **kwargs)
        if reason == "quick_take_30m" and current_time is not None:
            self._qt_last = current_time
        return reason

    def confirm_trade_entry(self, pair, order_type, amount, rate, time_in_force,
                            current_time, entry_tag, side, **kwargs):
        ok = super().confirm_trade_entry(pair, order_type, amount, rate, time_in_force,
                                         current_time, entry_tag, side, **kwargs)
        if not ok or self._qt_last is None or current_time is None:
            return ok
        elapsed = (current_time - self._qt_last).total_seconds() / 60.0
        if 0 <= elapsed < self.quick_take_lockout_minutes:
            return False
        return True


# Lockout must sit *before* QuickTakeMixin: its custom_exit has to see the
# "quick_take_30m" reason that QuickTakeMixin produces on the way out.
class E0V1E64_V26_F40_PT4(LockoutMixin, QuickTakeMixin, E0V1E64_V26_F40_FINAL):
    quick_take_lockout_minutes = 240


class E0V1E64_V26_F40_PT1(LockoutMixin, QuickTakeMixin, E0V1E64_V26_F40_FINAL):
    quick_take_lockout_minutes = 60
