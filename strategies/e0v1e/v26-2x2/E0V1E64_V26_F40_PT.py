"""F40_FINAL + quick profit take: after 30 minutes, bank any +1% position.

Rationale (signal-level path study): at T=60m the in-trade P&L is strongly
mean-reverting here -- trades that are up at 60m give back their gain on
average (-1.0 to -4.0pp), while trades that are down at 60m recover
(+1.6 to +3.9pp).  So the actionable side is taking profit early, not
cutting losers.  The only rule with the same sign in 2024, 2025 and 2026
is "at 30 minutes, exit if P&L >= +1%".
"""
from E0V1E64_V26_F40_FINAL import E0V1E64_V26_F40_FINAL


class QuickTakeMixin:
    quick_take_minutes = 30
    quick_take_profit = 0.01

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        reason = super().custom_exit(pair, trade, current_time, current_rate,
                                     current_profit, **kwargs)
        opened = getattr(trade, "open_date_utc", None)
        if opened is not None and current_time is not None:
            held = (current_time - opened).total_seconds() / 60.0
            if held >= self.quick_take_minutes and current_profit >= self.quick_take_profit:
                return "quick_take_30m"
        return reason


class E0V1E64_V26_F40_PT(QuickTakeMixin, E0V1E64_V26_F40_FINAL):
    pass
