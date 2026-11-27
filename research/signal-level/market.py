"""Market-regime features on the 5m grid, one file per year.

Built on the traded pairs' own 5m closes so a signal at T only ever sees bars
that closed at or before T.  (An hourly resample labelled at the bucket start
would have looked up to 55 minutes into the future.)

br1   share of the universe that is up over the last hour
mkt1  mean 1h return across the universe
br24  share up over 24h, mkt24 mean 24h return
plus BTC's own 1h / 24h / 7d state.
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
DATA = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data"
DIRS = {2024: "okx_2024", 2025: "okx_2025_full_server_archive", 2026: "okx_2026_combined"}


def load_close(path: str) -> pd.Series:
    df = pd.read_feather(path, columns=["date", "close"])
    return pd.Series(df["close"].to_numpy(), index=pd.to_datetime(df["date"], utc=True))


def main() -> None:
    year = int(sys.argv[1])
    sig = pd.read_feather(f"{S}/sig_okx_{year}_srv.ft")
    pairs = sorted(sig["pair"].unique())
    d = f"{DATA}/{DIRS[year]}/futures"
    closes = {}
    idx = None
    for pair in pairs:
        stem = f"{pair.split('/')[0]}_USDT_USDT"
        try:
            s = load_close(f"{d}/{stem}-5m-futures.feather")
        except FileNotFoundError:
            continue
        s = s[~s.index.duplicated()].sort_index()
        closes[stem] = s
        idx = s.index if idx is None else idx.union(s.index)
    btc = load_close(f"{d}/BTC_USDT_USDT-5m-futures.feather")
    btc = btc[~btc.index.duplicated()].sort_index()
    idx = idx.union(btc.index)
    print(f"{year}: {len(closes)} pairs, {len(idx)} bars", flush=True)

    up1 = np.zeros(len(idx)); n1 = np.zeros(len(idx))
    up24 = np.zeros(len(idx)); n24 = np.zeros(len(idx))
    s1 = np.zeros(len(idx)); s24 = np.zeros(len(idx))
    for stem, s in closes.items():
        r1 = s.pct_change(12).reindex(idx).to_numpy()
        r24 = s.pct_change(288).reindex(idx).to_numpy()
        v1 = np.isfinite(r1)
        up1[v1] += (r1[v1] > 0)
        n1[v1] += 1
        s1[v1] += r1[v1]
        v24 = np.isfinite(r24)
        up24[v24] += (r24[v24] > 0)
        n24[v24] += 1
        s24[v24] += r24[v24]
    with np.errstate(invalid="ignore", divide="ignore"):
        out = pd.DataFrame({
            "hour_ts": idx,
            "br1": up1 / n1, "mkt1": s1 / n1,
            "br24": up24 / n24, "mkt24": s24 / n24,
        })
    br = btc.reindex(idx)
    out["btc_ret1h"] = br.pct_change(12).to_numpy()
    out["btc_ret24"] = br.pct_change(288).to_numpy()
    out["btc_ret7d"] = br.pct_change(2016).to_numpy()
    out["btc_ma120_r"] = (br / br.rolling(120).mean() - 1.0).to_numpy()
    out["btc_ma240_r"] = (br / br.rolling(240).mean() - 1.0).to_numpy()
    out["btc_rng24"] = ((br - br.rolling(288).min()) /
                        (br.rolling(288).max() - br.rolling(288).min()).replace(0, np.nan)).to_numpy()
    ret = br.pct_change()
    out["btc_atr_pct"] = ret.rolling(14).std().to_numpy()
    out["btc_rsi_f"] = ((ret.clip(lower=0).ewm(alpha=1/183, adjust=False).mean() /
                         (-ret).clip(lower=0).ewm(alpha=1/183, adjust=False).mean())
                        .pipe(lambda rs: 100 - 100 / (1 + rs))).to_numpy()
    out.to_feather(f"{S}/mkt_okx_{year}.ft")
    print(f"wrote {len(out)} bars, {out.shape[1]} cols", flush=True)


if __name__ == "__main__":
    main()
