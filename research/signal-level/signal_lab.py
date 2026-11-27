"""Signal-level backtest for the frozen E0V1E64 V26 F40 strategy.

Each entry signal becomes an independent simulated trade (no capital, slot or
compounding constraint) so the per-signal edge can be measured on a large
sample instead of one path-dependent portfolio run.

The exit replay mirrors freqtrade backtesting: signal on candle close, fill at
next open, custom_exit sees the current candle open plus the previous candle
indicators, custom_stoploss sees the worst-case bound of the candle and only
ever tightens, and a custom exit wins over a stop hit in the same candle.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
import pandas_ta as pta
import talib.abstract as ta

P = {
    "buy_rsi_fast_32": 63.0,
    "buy_rsi_32": 40.0,
    "buy_sma15_32": 0.935,
    "buy_cti_32": 0.78,
    "buy_rsi_period": 47,
    "buy_rsi_fast_period": 183,
    "buy_rsi_slow_period": 81,
    "buy_sma_period": 46,
    "sell_fastx": 84.0,
    "sell_loss_cci": 120.0,
    "sell_loss_cci_profit": -0.05,
    "short_cti_32": -0.66,
    "short_fastk": 6.0,
    "short_rsi_32": 55.0,
    "short_rsi_fast_32": 40.0,
    "short_sma15_32": 1.019,
    "short_cci": 480.0,
    "stoploss": -0.25,
    "btc_ret24_short_new_min": 0.015405078725644741,
    "btc_ret24_buy1_min": -0.030291256167492262,
}

COOLDOWN_CANDLES = 6
MIN_WORST_LOSS = -0.05
RECOVERY_DIVISOR = 3.0
V5_MAX_EXTENSION_MINUTES = 60
BASE_FEE = 0.0005
# Optional time-stop policy: close the trade once it has been open for
# CUT["after"] minutes and is still losing at least CUT["thr"].  None = off.
CUT: dict | None = None
# Optional per-bar path recorder: when a list is assigned, every simulated bar
# appends (minutes, profit_at_this_bar_open, mfe_so_far, mae_so_far).
# The excursions only use bars that were already closed when the decision is
# taken, so they are usable at that moment (no look-ahead).
PATH_BUF: list | None = None


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["sma_15"] = ta.SMA(df, timeperiod=P["buy_sma_period"])
    df["cti"] = pta.cti(df["close"], length=20)
    df["rsi"] = ta.RSI(df, timeperiod=P["buy_rsi_period"])
    df["rsi_fast"] = ta.RSI(df, timeperiod=P["buy_rsi_fast_period"])
    df["rsi_slow"] = ta.RSI(df, timeperiod=P["buy_rsi_slow_period"])
    df["fastk"] = ta.STOCHF(df, 5, 3, 0)["fastk"]
    df["cci"] = ta.CCI(df, timeperiod=20)
    df["ma120"] = ta.MA(df, timeperiod=120)
    df["ma240"] = ta.MA(df, timeperiod=240)
    df["atr"] = ta.ATR(df, timeperiod=14)
    df["atr_pct"] = df["atr"] / df["close"]
    return df


def build_signals(df: pd.DataFrame, btc_ret24: pd.Series) -> pd.DataFrame:
    """Reproduce populate_entry_trend plus OptimizedEntryGateMixin."""
    close = df["close"]
    rsl = df["rsi_slow"]
    btc_ret24 = pd.Series(np.asarray(btc_ret24, dtype=float), index=df.index)
    uptrend = close > df["ma240"]
    downtrend = close < df["ma240"]

    buy_1 = (
        (rsl < rsl.shift(1))
        & (df["rsi_fast"] < P["buy_rsi_fast_32"])
        & (df["rsi"] > P["buy_rsi_32"])
        & (close < df["sma_15"] * P["buy_sma15_32"])
        & (df["cti"] < P["buy_cti_32"])
        & uptrend
    )
    buy_new = (
        (rsl < rsl.shift(1))
        & (df["rsi_fast"] < 34)
        & (df["rsi"] > 28)
        & (close < df["sma_15"] * 0.96)
        & (df["cti"] < P["buy_cti_32"])
    )
    short_1 = (
        (rsl > rsl.shift(1))
        & (df["rsi_fast"] > P["short_rsi_fast_32"])
        & (df["rsi"] < P["short_rsi_32"])
        & (close > df["sma_15"] * P["short_sma15_32"])
        & (df["cti"] > P["short_cti_32"])
        & (close < df["ma120"])
        & downtrend
    )
    short_new = (
        (rsl > rsl.shift(1))
        & (df["rsi_fast"] > 66)
        & (df["rsi"] < 72)
        & (close > df["sma_15"] * 1.04)
        & (df["cti"] > P["short_cti_32"])
    )

    gate_short_new = (btc_ret24 >= P["btc_ret24_short_new_min"]).fillna(False)
    gate_buy_1 = (btc_ret24 >= P["btc_ret24_buy1_min"]).fillna(False)
    buy_1 = buy_1 & gate_buy_1
    short_new = short_new & gate_short_new

    out = pd.DataFrame(index=df.index)
    out["enter_long"] = (buy_1 | buy_new).astype(int)
    out["enter_short"] = (short_1 | short_new).astype(int)
    tag = pd.Series("", index=df.index, dtype=object)
    tag = tag.mask(buy_1, tag + "buy_1,")
    tag = tag.mask(buy_new, tag + "buy_new,")
    tag = tag.mask(short_1, tag + "short_1,")
    tag = tag.mask(short_new, tag + "short_new,")
    out["tag"] = tag
    return out


def prepare(df: pd.DataFrame, btc_ret24: pd.Series) -> dict:
    df = add_indicators(df)
    sig = build_signals(df, btc_ret24)
    cols = {
        "open": df["open"].to_numpy(float),
        "high": df["high"].to_numpy(float),
        "low": df["low"].to_numpy(float),
        "close": df["close"].to_numpy(float),
        "fastk": df["fastk"].to_numpy(float),
        "cci": df["cci"].to_numpy(float),
        "ma120": df["ma120"].to_numpy(float),
        "ma240": df["ma240"].to_numpy(float),
        "atr_pct": df["atr_pct"].to_numpy(float),
        "date": df["date"].to_numpy(),
    }
    return {"df": df, "sig": sig, "cols": cols}


@dataclass
class Trade:
    pair: str
    side: str
    tag: str
    entry_idx: int
    entry_time: object
    entry_price: float
    atr_pct: float
    exit_idx: int = -1
    exit_time: object = None
    exit_price: float = 0.0
    reason: str = ""
    mae: float = 0.0
    mfe: float = 0.0


def _short_stop_tier(profit: float) -> float:
    if profit >= 0.10:
        return -0.04
    if profit >= 0.05:
        return -0.02
    if profit >= 0.03:
        return -0.002
    return -0.15


def _long_stop_tier(tag: str, profit: float):
    if profit >= 0.05:
        return -0.002
    if tag == "buy_new" and profit >= 0.03:
        return -0.003
    return None


def simulate_trade(
    pair: str,
    side: str,
    tag: str,
    i: int,
    cols: dict,
    n: int,
    entry_price: float = None,
):
    """Open at the next candle open and replay freqtrade exit chain.

    Mirrors strategy/interface.py: ft_stoploss_adjust anchors the stop on the
    *best* price of the candle (low for shorts, high for longs) and only ever
    tightens it, the hit test uses the opposite extreme, and a trailing stop
    armed and hit on the entry candle exits at the open plus one stop step.
    """
    j0 = i + 1
    if j0 >= n:
        return None
    o, h, l, c = cols["open"], cols["high"], cols["low"], cols["close"]
    fastk, cci = cols["fastk"], cols["cci"]
    ma120, ma240 = cols["ma120"], cols["ma240"]
    dates = cols["date"]

    entry = float(o[j0]) if entry_price is None else float(entry_price)
    if not np.isfinite(entry) or entry <= 0:
        return None
    short = side == "short"
    atr_pct = cols["atr_pct"][i]
    tr = Trade(
        pair=pair,
        side=side,
        tag=tag,
        entry_idx=j0,
        entry_time=dates[j0],
        entry_price=entry,
        atr_pct=float(atr_pct) if np.isfinite(atr_pct) else np.nan,
    )

    if short:
        stop = entry * (1 + abs(P["stoploss"]))
    else:
        stop = entry * (1 - abs(P["stoploss"]))
    stop_pct = abs(P["stoploss"])
    trailing = False
    worst = None
    hi_run = None
    lo_run = None
    min_rate = entry
    hold_max_profit = None
    in_hold = False
    in_hold1 = False
    ext = None

    def prof(price):
        if short:
            return (entry - price) / entry
        return (price - entry) / entry

    for j in range(j0, n):
        k = j - 1
        hi = float(h[j])
        lo = float(l[j])
        rate = float(o[j])
        profit = prof(rate)
        minutes = (dates[j] - dates[j0]).total_seconds() / 60.0

        if lo < min_rate:
            min_rate = lo
        min_profit = prof(min_rate)

        if PATH_BUF is not None and j > j0:
            hj, lj = float(h[j - 1]), float(l[j - 1])
            hi_run = hj if hi_run is None else max(hi_run, hj)
            lo_run = lj if lo_run is None else min(lo_run, lj)

        worst = profit if worst is None else min(worst, profit)

        if PATH_BUF is not None:
            if hi_run is None:
                mfe_so_far = mae_so_far = 0.0
            elif short:
                mfe_so_far = (entry - lo_run) / entry
                mae_so_far = (entry - hi_run) / entry
            else:
                mfe_so_far = (hi_run - entry) / entry
                mae_so_far = (entry - lo_run) / entry
            PATH_BUF.append((minutes, profit, mfe_so_far, mae_so_far))
        if minutes > 90 and profit < 0.03:
            in_hold, in_hold1, hold_max_profit = False, False, None

        reason = None
        if not short:
            if c[k] > ma120[k] and c[k] > ma240[k]:
                if profit > -0.01:
                    if not in_hold:
                        in_hold, hold_max_profit = True, profit
                    elif profit > (hold_max_profit or 0):
                        hold_max_profit = profit
            if (entry - ma120[k]) / entry >= 0.10:
                in_hold1 = True

        if profit > 0:
            if (not short) and fastk[k] > P["sell_fastx"]:
                reason = "fastk_profit_sell"
            elif short and fastk[k] < P["short_fastk"]:
                reason = "fastk_profit_cover"

        if reason is None and min_profit <= -0.1 and profit > P["sell_loss_cci_profit"]:
            if (not short) and cci[k] > P["sell_loss_cci"]:
                reason = "cci_loss_sell"
            elif short and cci[k] < P["short_cci"]:
                reason = "cci_loss_cover"

        if reason is None and not short:
            if in_hold1 and c[k] < ma120[k]:
                in_hold1 = False
                reason = "ma120_sell_fast"
            elif in_hold and (hold_max_profit or 0) > 0.015 and profit < (hold_max_profit or 0) / 3:
                in_hold, hold_max_profit = False, None
                reason = "ma120_profit_protect"
            elif in_hold and c[k] < ma120[k] and c[k] < ma240[k]:
                in_hold, hold_max_profit = False, None
                reason = "ma120_sell"

        favorable = False
        if k >= 12:
            if short:
                favorable = bool(c[k] < ma240[k] and ma120[k] < float(ma120[k - 12]))
            else:
                favorable = bool(c[k] > ma240[k] and ma120[k] > float(ma120[k - 12]))

        fastk_reasons = ("fastk_profit_cover", "fastk_profit_sell")
        if ext is not None:
            peak = max(float(ext["peak"]), profit)
            ext["peak"] = peak
            if profit <= max(0.002, peak * 0.5):
                reason = "v5_profit_floor"
            elif minutes - ext["started_off"] >= V5_MAX_EXTENSION_MINUTES:
                reason = "v5_extension_timeout"
            elif not favorable:
                reason = "v5_trend_end"
            elif reason not in fastk_reasons:
                pass
            else:
                reason = None
        elif reason in fastk_reasons and favorable and 0.005 <= profit < 0.03:
            ext = {"started_off": minutes, "peak": profit}
            reason = None

        if worst is not None and worst <= MIN_WORST_LOSS and profit >= worst / RECOVERY_DIVISOR:
            reason = "loss_half_recovery"

        if reason is None and CUT is not None:
            if minutes >= CUT["after"] and profit <= CUT["thr"]:
                reason = "time_cut"

        if reason:
            tr.exit_idx = j
            tr.exit_time = dates[j]
            tr.exit_price = rate
            tr.reason = reason
            break

        dir_correct = (stop > hi) if short else (stop < lo)
        if dir_correct:
            bound = lo if short else hi
            if short:
                tier = _short_stop_tier(prof(bound))
            else:
                tier = _long_stop_tier(tag, prof(bound))
            if tier is not None:
                if short:
                    cand = bound * (1 + abs(tier))
                else:
                    cand = bound * (1 - abs(tier))
                if (short and cand < stop) or ((not short) and cand > stop):
                    stop = cand
                    stop_pct = abs(tier)
                    trailing = True

        hit = (stop <= hi) if short else (stop >= lo)
        if hit:
            if short and stop < lo:
                px = rate
            elif (not short) and stop > hi:
                px = rate
            elif trailing and j == j0:
                if short:
                    px = min(hi, rate * (1 + stop_pct))
                else:
                    px = max(lo, rate * (1 - stop_pct))
            else:
                px = stop
            tr.exit_idx = j
            tr.exit_time = dates[j]
            tr.exit_price = float(px)
            tr.reason = "trailing_stop_loss" if trailing else "stoploss"
            break
    else:
        tr.exit_idx = n - 1
        tr.exit_time = dates[n - 1]
        tr.exit_price = float(c[n - 1])
        tr.reason = "end_of_data"

    lo_h = float(np.min(l[j0: tr.exit_idx + 1]))
    hi_h = float(np.max(h[j0: tr.exit_idx + 1]))
    if short:
        tr.mae = (entry - hi_h) / entry
        tr.mfe = (entry - lo_h) / entry
    else:
        tr.mae = (entry - lo_h) / entry
        tr.mfe = (hi_h - entry) / entry
    return tr


def run_pair(
    pair: str,
    df: pd.DataFrame,
    btc_ret24: pd.Series,
    mode: str = "independent",
    fee_per_side: float = BASE_FEE,
):
    state = prepare(df, btc_ret24)
    sig = state["sig"]
    cols = state["cols"]
    n = len(df)
    events = [(i, "long", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_long"].to_numpy())]
    events += [(i, "short", sig["tag"].iat[i]) for i in np.flatnonzero(sig["enter_short"].to_numpy())]
    events.sort()

    rows = []
    if mode == "sequential":
        busy_until = -1
        for i, side, tag in events:
            if i <= busy_until:
                continue
            tr = simulate_trade(pair, side, tag, i, cols, n)
            if tr is None:
                continue
            busy_until = tr.exit_idx + COOLDOWN_CANDLES
            rows.append(to_row(pair, tr, fee_per_side))
    else:
        last_signal = {}
        for i, side, tag in events:
            prev = last_signal.get(side)
            if prev is not None and i - prev < COOLDOWN_CANDLES:
                continue
            last_signal[side] = i
            tr = simulate_trade(pair, side, tag, i, cols, n)
            if tr is None:
                continue
            rows.append(to_row(pair, tr, fee_per_side))
    return rows


def to_row(pair: str, tr: Trade, fee: float) -> dict:
    if tr.side == "short":
        gross = (tr.entry_price - tr.exit_price) / tr.entry_price
    else:
        gross = (tr.exit_price - tr.entry_price) / tr.entry_price
    return {
        "pair": pair,
        "side": tr.side,
        "tag": tr.tag,
        "entry_time": tr.entry_time,
        "exit_time": tr.exit_time,
        "entry_price": tr.entry_price,
        "exit_price": tr.exit_price,
        "gross": gross,
        "net": gross - 2 * fee,
        "reason": tr.reason,
        "minutes": (tr.exit_time - tr.entry_time).total_seconds() / 60.0,
        "atr_pct": tr.atr_pct,
        "mae": tr.mae,
        "mfe": tr.mfe,
    }