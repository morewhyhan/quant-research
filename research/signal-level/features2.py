"""Second wave of ex-ante features: relative strength and signal crowding.

rel1h / rel24h = the pair's move minus the whole-universe move (idiosyncratic
pop).  cong_N = how many other signals already fired in the N minutes BEFORE
this one (strictly backward: no future information).  pair_sig24 = how many
times this pair itself signalled in the past 24h.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def main() -> None:
    d = pd.read_feather(f"{S}/ds_okx.ft")
    d["rel1h"] = d["ret1h"] - d["mkt1"]
    d["rel24h"] = d["ret24h"] - d["mkt24"]
    t = d["entry_time"].to_numpy().astype("datetime64[ns]").astype("int64") // 10**9
    order = np.argsort(t)
    ts = t[order]
    for mins in (15, 60, 240):
        lo = np.searchsorted(ts, ts - mins * 60, "left")
        hi = np.searchsorted(ts, ts, "left")  # strictly before: no lookahead
        out = np.empty(len(ts), dtype=float)
        out[order] = np.arange(len(ts)) - lo - (np.arange(len(ts)) - hi) * 0 - 0
        out[order] = hi - lo
        d[f"cong{mins}"] = out
    cnt = np.zeros(len(d))
    for _, idx in d.groupby("pair").indices.items():
        o = idx[np.argsort(t[idx])]
        x = t[o]
        a = np.searchsorted(x, x - 86400, "left")
        cnt[o] = np.arange(len(o)) - a
    d["pair_sig24"] = cnt
    d.to_feather(f"{S}/ds_okx.ft")
    for c in ("cong15", "cong60", "cong240", "pair_sig24", "rel1h"):
        q = pd.qcut(d[c], 5, duplicates="drop")
        print(c, (d.groupby(q, observed=True)["net"].mean() * 100).round(3).to_dict())


if __name__ == "__main__":
    main()
