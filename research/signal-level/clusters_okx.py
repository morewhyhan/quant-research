"""Cluster-position effect, OKX-only pool."""
import numpy as np
import pandas as pd

FILES = {
    "2024": "/mnt/d/crypto-data/sigval/sig_okx_2024_ind.ft",
    "2025": "/mnt/d/crypto-data/sigval/sig_okx_2025_ind_v3.ft",
    "2026": "/mnt/d/crypto-data/sigval/sig_okx_2026_ind.ft",
}

for label, path in FILES.items():
    df = pd.read_feather(path)
    df["entry_time"] = pd.to_datetime(df["entry_time"], utc=True)
    df = df.sort_values(["pair", "side", "entry_time"])
    gap = df.groupby(["pair", "side"])["entry_time"].diff().dt.total_seconds().div(300)
    df["gap"] = gap.fillna(1e9)
    df["bucket"] = pd.cut(df["gap"], [-1, 6, 12, 48, 288, 1e8],
                          labels=["<=6", "7-12", "13-48", "49-288", ">288"])
    tab = df.groupby("bucket", observed=True)["net"].agg(["count", "mean"]).round(5)
    print(f"== {label} n={len(df)}")
    for b, r in tab.iterrows():
        print(f"   {b:>6}  n={int(r['count']):>5}  mean={r['mean']*100:+.3f}%")
    fresh = df[df["bucket"] == ">288"]
    rest = df[df["bucket"] != ">288"]
    print(f"   fresh {len(fresh)/len(df)*100:.1f}% {fresh['net'].mean()*100:+.3f}% | rest {rest['net'].mean()*100:+.3f}%")
