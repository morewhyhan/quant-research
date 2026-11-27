"""Summarise the time-stop sweep: same entries, different give-up rule."""
from __future__ import annotations

import numpy as np
import pandas as pd

S = "/mnt/d/crypto-data/sigval"
POL = ["base", "cut2h", "cut4h", "cut8h", "cut4h-3pct", "cut2h+8h"]


def se_week(d: pd.DataFrame) -> float:
    m = d["net"].mean()
    g = d.groupby("week")["net"].agg(["sum", "count"])
    var = (((g["sum"] - g["count"] * m) ** 2).sum()) / (len(d) ** 2)
    return float(np.sqrt(var))


for year in (2025, 2026):
    print(f"\n=== {year}")
    print(f"{'policy':>10} {'n':>5} {'mean%':>7} {'med%':>7} {'PF':>6} {'t':>6} "
          f"{'sum%':>8} {'worst5%':>8} {'>8h n':>6} {'>8h mean%':>10}")
    for p in POL:
        d = pd.read_feather(f"{S}/cut_{p}_{year}.ft")
        d["week"] = pd.to_datetime(d["entry_time"], utc=True).dt.strftime("%G-W%V")
        x = d["net"].to_numpy()
        w, l = x[x > 0].sum(), x[x < 0].sum()
        se = se_week(d)
        long_ = d[d["minutes"] >= 480]
        print(f"{p:>10} {len(d):>5} {x.mean()*100:>+7.3f} {np.median(x)*100:>+7.3f} "
              f"{w/abs(l):>6.3f} {x.mean()/se:>+6.2f} {x.sum()*100:>+8.0f} "
              f"{np.sort(x)[:max(1,len(x)//20)].mean()*100:>+8.2f} {len(long_):>6} "
              f"{long_['net'].mean()*100 if len(long_) else 0:>+10.2f}")
