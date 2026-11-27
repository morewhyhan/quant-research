"""Join signal rows, pair-level features and market-regime features into one table."""
from __future__ import annotations

import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def load() -> pd.DataFrame:
    fr = []
    for y in (2024, 2025, 2026):
        f = pd.read_feather(f"{S}/feat_okx_{y}.ft")
        f["entry_time"] = pd.to_datetime(f["entry_time"], utc=True)
        f["exit_time"] = pd.to_datetime(f["exit_time"], utc=True)
        f["year"] = y
        m = pd.read_feather(f"{S}/mkt_okx_{y}.ft")
        m["hour_ts"] = pd.to_datetime(m["hour_ts"], utc=True)
        f = pd.merge_asof(
            f.sort_values("entry_time"), m.sort_values("hour_ts"),
            left_on="entry_time", right_on="hour_ts",
            direction="backward", allow_exact_matches=False,
        )
        fr.append(f)
    df = pd.concat(fr, ignore_index=True)
    df["week"] = df["entry_time"].dt.strftime("%G-W%V")
    df["quarter"] = df["entry_time"].dt.to_period("Q").astype(str)
    df["side"] = df["side"].astype(str)
    df["tag"] = df["tag"].astype(str).str.strip(",")
    return df


if __name__ == "__main__":
    d = load()
    d.to_feather(f"{S}/ds_okx.ft")
    print(len(d), d.shape)
    print(d[["br1", "mkt1", "btc_ret1h"]].describe().round(4).to_string())
