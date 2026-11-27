"""Attach entry-time (ex-ante) features to every signal.

Every column is computable from bars that CLOSE before the fill: the signal is
decided at bar t close, the fill happens at t+1 open.  Indicators are
hand-rolled (the venv has no ta / pandas_ta) and follow the usual definitions:
Wilder RSI/ATR, CCI on typical price, fast %K, and CTI = rolling correlation of
close with a linear ramp (that is why its thresholds sit in [-1, 1]).
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
DATA = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
DIRS = {2024: "okx_2024", 2025: "okx_2025_full_server_archive", 2026: "okx_2026_combined"}


def rsi(s: pd.Series, n: int) -> pd.Series:
    d = s.diff()
    up = d.clip(lower=0.0)
    dn = (-d).clip(lower=0.0)
    au = up.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    ad = dn.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    return 100.0 - 100.0 / (1.0 + au / ad.replace(0.0, np.nan))


def atr(h: pd.Series, l: pd.Series, c: pd.Series, n: int) -> pd.Series:
    pc = c.shift(1)
    tr = pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()


def cci(h: pd.Series, l: pd.Series, c: pd.Series, n: int) -> pd.Series:
    tp = (h + l + c) / 3.0
    ma = tp.rolling(n, min_periods=n).mean()
    md = (tp - ma).abs().rolling(n, min_periods=n).mean()
    return (tp - ma) / (0.015 * md.replace(0.0, np.nan))


def fastk(h: pd.Series, l: pd.Series, c: pd.Series, n: int = 5) -> pd.Series:
    hh = h.rolling(n, min_periods=n).max()
    ll = l.rolling(n, min_periods=n).min()
    return 100.0 * (c - ll) / (hh - ll).replace(0.0, np.nan)


def cti(c: pd.Series, n: int = 20) -> pd.Series:
    x = pd.Series(np.arange(len(c), dtype=float), index=c.index)
    return c.rolling(n, min_periods=n).corr(x)


def pair_features(df: pd.DataFrame) -> pd.DataFrame:
    c, h, l, v = df["close"], df["high"], df["low"], df["volume"]
    out = pd.DataFrame(index=df.index)
    out["date"] = df["date"]
    out["ret1h"] = c.pct_change(12)
    out["ret24h"] = c.pct_change(288)
    out["ret7d"] = c.pct_change(2016)
    out["ret3d"] = c.pct_change(864)
    out["ret30d"] = c.pct_change(8640)
    hi30 = h.rolling(8640, min_periods=2880).max()
    lo30 = l.rolling(8640, min_periods=2880).min()
    out["rng30"] = (c - lo30) / (hi30 - lo30).replace(0.0, np.nan)
    out["dd30"] = c / hi30 - 1.0
    hi288 = h.rolling(288, min_periods=288).max()
    lo288 = l.rolling(288, min_periods=288).min()
    out["rng_pos"] = (c - lo288) / (hi288 - lo288).replace(0.0, np.nan)
    out["d_hi"] = c / hi288 - 1.0
    out["d_lo"] = c / lo288 - 1.0
    out["qv24"] = (c * v).rolling(288, min_periods=288).sum()
    vsum = v.rolling(288, min_periods=288).sum()
    out["vol_ratio"] = vsum / vsum.rolling(8640, min_periods=1440).median()
    a = atr(h, l, c, 14)
    out["atr_pct"] = a / c
    out["atr_rank"] = out["atr_pct"].rolling(8640, min_periods=1440).rank(pct=True)
    out["rsi_f"] = rsi(c, 183)
    out["rsi_m"] = rsi(c, 47)
    out["rsi_s"] = rsi(c, 81)
    out["cti"] = cti(c, 20)
    out["fastk"] = fastk(h, l, c, 5)
    out["cci"] = cci(h, l, c, 20)
    ma120 = c.rolling(120, min_periods=120).mean()
    ma240 = c.rolling(240, min_periods=240).mean()
    sma15 = c.rolling(15, min_periods=15).mean()
    out["ma120_r"] = c / ma120 - 1.0
    out["ma240_r"] = c / ma240 - 1.0
    out["sma15_r"] = c / sma15 - 1.0
    out["ma240_slope"] = ma240 / ma240.shift(288) - 1.0
    out["ma960_r"] = c / c.rolling(960, min_periods=960).mean() - 1.0
    out["bars"] = np.arange(len(df), dtype=float)
    out["hour"] = df["date"].dt.hour
    out["dow"] = df["date"].dt.dayofweek
    return out


def main() -> None:
    year = int(sys.argv[1])
    sig = pd.read_feather(f"{S}/sig_okx_{year}_srv.ft")
    sig["entry_time"] = pd.to_datetime(sig["entry_time"], utc=True)
    d = f"{DATA}/{DIRS[year]}/futures"
    res = []
    pairs = sorted(sig["pair"].unique())
    for i, pair in enumerate(pairs, 1):
        stem = f"{pair.split('/')[0]}_USDT_USDT"
        df = pd.read_feather(f"{d}/{stem}-5m-futures.feather")
        df = df.sort_values("date").reset_index(drop=True)
        df["date"] = pd.to_datetime(df["date"], utc=True)
        f = pair_features(df)
        s = sig[sig["pair"] == pair].sort_values("entry_time")
        s = s.drop(columns=["atr_pct"])  # recomputed below from the same bars
        j = pd.merge_asof(
            s, f, left_on="entry_time", right_on="date",
            direction="backward", allow_exact_matches=False,
        )
        res.append(j)
        if i % 40 == 0:
            print(f"  [{i}/{len(pairs)}] {pair}", flush=True)
    out = pd.concat(res, ignore_index=True).drop(columns=["date"])
    out.to_feather(f"{S}/feat_okx_{year}.ft")
    bad = int(out[["rng_pos", "atr_pct", "rsi_f", "cti"]].isna().any(axis=1).sum())
    print(f"{year}: {len(out)} rows, {out.shape[1]} cols, NaN rows {bad}", flush=True)


if __name__ == "__main__":
    main()
