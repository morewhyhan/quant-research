"""NFI-SHORT-A：只把 funding 闸门打开，空单条件保持作者原样（研究用对照）。

原版空单条件本身是（与多单不对称）：
    (bear_reg | kumo_bear) & atr_pct>阈值 & ewo_1h < -1.5
    & rsi4 > 70 & close > ema20 * 1.056

bear_reg = close_4h < sma200_4h 且 close_1d < ema100_1d（两个条件同时成立）。
本文件唯一改动是 funding_ok：缺 funding_rate 列时放行。
其余（包括 8 小时时间止损、atr_mult_s=1.158）全部保持原样。
"""
from NostalgiaForInfinityV56 import NostalgiaForInfinityV56


class NFI_SHORT_AUTHORED(NostalgiaForInfinityV56):
    def funding_ok(self, r, side: str) -> bool:
        fr = r.get("funding_rate", None)
        if fr is None:
            return True
        try:
            if fr != fr:  # NaN
                return True
        except Exception:
            return True
        return fr <= self.max_funding if side == "long" else fr >= self.max_funding
