"""Compare the baseline run vs the RNG-gated run at trade level."""
import glob, json, zipfile

import numpy as np
import pandas as pd


def load(p):
    with zipfile.ZipFile(p) as z:
        name = [n for n in z.namelist() if n.endswith(".json")][0]
        d = json.loads(z.read(name))
    tr = pd.DataFrame(d["strategy"][next(iter(d["strategy"]))]["trades"])
    tr["open"] = pd.to_datetime(tr["open_date"], utc=True)
    return tr


paths = sorted(glob.glob("/mnt/d/crypto-data/bt/*.zip"))
base, rng = load(paths[0]), load(paths[1])

for nm, t in (("base", base), ("rng", rng)):
    pr = t["profit_ratio"] * 100
    print(f"{nm:5s} n={len(t):5d} mean={pr.mean():+.3f}%  med={pr.median():+.3f}%  "
          f"win={(pr > 0).mean() * 100:5.1f}%  avgwin={pr[pr > 0].mean():+.2f}%  avgloss={pr[pr <= 0].mean():+.2f}%  "
          f"sd={pr.std():.2f}  worst={pr.min():+.1f}")

kb = set(zip(base["pair"], base["open"]))
kr = set(zip(rng["pair"], rng["open"]))
print(f"\noverlap (pair, open_time): {len(kb & kr)}  base-only {len(kb - kr)}  rng-only {len(kr - kb)}")
print(f"base pairs {base['pair'].nunique()}  rng pairs {rng['pair'].nunique()}  "
      f"common pairs {len(set(base['pair']) & set(rng['pair']))}")

print("\nby exit reason, mean profit_ratio %:")
a = base.groupby("exit_reason")["profit_ratio"].agg(["count", "mean"]).mul([1, 100])
b = rng.groupby("exit_reason")["profit_ratio"].agg(["count", "mean"]).mul([1, 100])
cmp = a.join(b, lsuffix="_base", rsuffix="_rng", how="outer").fillna(0)
print(cmp.round(2).to_string())

print("\nby side:")
print(pd.concat([base.groupby("is_short")["profit_ratio"].agg(["count", "mean"]).mul([1, 100]).add_prefix("base_"),
                 rng.groupby("is_short")["profit_ratio"].agg(["count", "mean"]).mul([1, 100]).add_prefix("rng_")],
                axis=1).round(3).to_string())
print("\nentry tag counts:")
print(pd.concat([base["enter_tag"].value_counts().add_prefix("base_").rename_axis("tag"),
                 rng["enter_tag"].value_counts().add_prefix("rng_")], axis=1).fillna(0).astype(int).to_string())
