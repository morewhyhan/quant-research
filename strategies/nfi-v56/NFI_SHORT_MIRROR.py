"""NFI-SHORT-B：把作者的多单条件逐条镜像成空单（研究用）。

为什么需要这个文件
------------------
原版 NostalgiaForInfinityV56 写了空单分支，但它被 funding_ok(r, "short")
（要求 funding_rate >= 0.0001）挡住；回测数据里没有 funding_rate 列，
r.get("funding_rate", 0.0) 恒为 0.0 -> 空单永远不触发（2024/2025 两次
复现都是 100% 多单）。同时它的空单条件本身是"不对称"的：

    多单：ewo_1h > +0.286, rsi4 < 35, close < ema50 * 0.975
    原空单：ewo_1h < -1.5  , rsi4 > 70, close > ema20 * 1.056

本文件（B 版）做的是"严格镜像"，只把每一条按对称方向改写：

    趋势：close_4h < sma200_4h      （原：>）
    云层：kumo_bear 或 in_kumo      （原：kumo_bull 或 in_kumo）
    动能：ewo_1h < -0.286            （原：> +0.286）
    超买：rsi4 > 65                   （原：< 35）
    偏离：close > ema50 * 1.025      （原：< ema50 * 0.975）
    funding：fr >= 阈值；无该列时视为中性放行（原：直接判 False）

出场同样镜像：空单的快速止盈与时间止损按多单的结构改写（时间上限同为
23.394 小时，原版是 8 小时）。

对照组见 NFI_SHORT_AUTHORED.py（只打开 funding 闸门，条件保持作者原样）。
"""
import pandas as pd
from freqtrade.strategy import DecimalParameter

from NostalgiaForInfinityV56 import NostalgiaForInfinityV56


class NFI_SHORT_MIRROR(NostalgiaForInfinityV56):
    # 镜像后的三个空单参数（原版：ewo -0.7 / rsi 72 / offset 1.056）
    ewo_short_thr = DecimalParameter(-2.0, 0.0, default=-0.286, space="sell")
    rsi_short_min = DecimalParameter(55, 80, default=65, space="sell")
    short_offset = DecimalParameter(1.010, 1.060, default=1.025, space="sell")
    # 追踪止损倍数与多单一致（原版空单用 1.158，多单 1.50）
    atr_mult_s = DecimalParameter(0.80, 1.20, default=1.50, space="sell")
    # 空单最长持有时间，与多单一致（原版 8 小时）
    time_exit_short_h = 23.394

    def funding_ok(self, r, side: str) -> bool:
        """缺 funding_rate 列时两侧都放行；有该列时按方向判定。"""
        fr = r.get("funding_rate", None)
        if fr is None:
            return True
        try:
            if fr != fr:  # NaN
                return True
        except Exception:
            return True
        return fr <= self.max_funding if side == "long" else fr >= self.max_funding

    def populate_entry_trend(self, df, metadata):
        df[["enter_long", "enter_short"]] = 0
        df["enter_tag"] = None

        need_cols = [
            f"close_{self.inf_4h}", f"sma_200_{self.inf_4h}",
            f"kumo_top_{self.inf_4h}", f"kumo_bottom_{self.inf_4h}",
            f"close_{self.inf_1d}", f"ema_100_{self.inf_1d}",
            f"ewo_{self.inf_1h}",
        ]
        if not all(c in df.columns for c in need_cols):
            return df

        c4 = df[f"close_{self.inf_4h}"]
        sma4 = df[f"sma_200_{self.inf_4h}"]
        trend_up = c4 > sma4
        trend_dn = c4 < sma4
        in_kumo = (c4 < df[f"kumo_top_{self.inf_4h}"]) & (c4 > df[f"kumo_bottom_{self.inf_4h}"])
        kumo_bull = c4 > df[f"kumo_top_{self.inf_4h}"]
        kumo_bear = c4 < df[f"kumo_bottom_{self.inf_4h}"]

        ewo = df[f"ewo_{self.inf_1h}"]
        vol_ok = df["atr_pct"] > self.min_atr_pct.value
        fund_long = df.apply(lambda r: self.funding_ok(r, "long"), axis=1)
        fund_short = df.apply(lambda r: self.funding_ok(r, "short"), axis=1)

        long_cond = (
            (trend_up | kumo_bull | in_kumo)
            & vol_ok
            & (ewo > self.ewo_long_thr.value)
            & (df["rsi_fast"] < 35)
            & (df["close"] < df["ema_50"] * self.low_offset.value)
            & fund_long
        )
        short_cond = (
            (trend_dn | kumo_bear | in_kumo)
            & vol_ok
            & (ewo < self.ewo_short_thr.value)
            & (df["rsi_fast"] > self.rsi_short_min.value)
            & (df["close"] > df["ema_50"] * self.short_offset.value)
            & fund_short
        )

        df.loc[long_cond, ["enter_long", "enter_tag"]] = [1, "long"]
        df.loc[short_cond, ["enter_short", "enter_tag"]] = [1, "short_mirror"]
        return df

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kw):
        held = current_time - trade.open_date
        if trade.is_short:
            if held > pd.Timedelta(hours=2) and current_profit > self.fast_roi_thr:
                return "tp_short_fast"
            if held > pd.Timedelta(hours=self.time_exit_short_h):
                return "time_exit_short"
            return None
        return super().custom_exit(pair, trade, current_time, current_rate, current_profit, **kw)
