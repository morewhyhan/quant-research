from E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE import E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE


class E0V1E64_V26_V3_CLOSEONLY(E0V1E64_V26_GATED_DYNAMIC_RECOVERY_LIVE):
    """诊断用：去掉回测的"K 线内极值"优势。

    回测里 ft_stoploss_adjust 会把短单的 current_rate 换成当根 K 线的最低价
    （见 freqtrade strategy/interface.py:  bound = low if trade.is_short else high），
    于是 custom_stoploss 能看到收盘价永远看不到的瞬时极值。
    这里把 low/high 丢掉，等价于"只能按收盘价做决策"，与实盘一致。
    """

    def ft_stoploss_adjust(self, current_rate, trade, current_time, current_profit,
                           force_stoploss, low=None, high=None, after_fill=False):
        return super().ft_stoploss_adjust(
            current_rate, trade, current_time, current_profit, force_stoploss,
            low=None, high=None, after_fill=after_fill,
        )
