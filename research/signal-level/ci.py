"""Cluster-bootstrap CI for traded vs skipped signal subsets."""
from __future__ import annotations

import numpy as np
import pandas as pd

SIG = "/mnt/d/crypto-data/sigval/sig_okx_2025_ind_v2.ft"
FT = "/mnt/d/crypto-data/sigval/ft_okx_2025.csv"


def boot(x: np.ndarray, weeks: np.ndarray, n_boot: int = 4000, seed: int = 3):
    rng = np.random.default_rng(seed)
    uniq = np.unique(weeks)
    idx = {g: np.flatnonzero(weeks == g) for g in uniq}
    out = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.choice(uniq, size=len(uniq), replace=True)
        out[b] = np.concatenate([x[idx[g]] for g in pick]).mean()
    return np.percentile(out, [2.5, 50, 97.5])


def main() -> None:
    sig = pd.read_feather(SIG)
    sig["entry_time"] = pd.to_datetime(sig["entry_time"], utc=True)
    ft = pd.read_csv(FT)
    ft["open_date"] = pd.to_datetime(ft["open_date"], utc=True)
    traded = set(zip(ft["pair"], ft["open_date"]))
    sig["traded"] = [k in traded for k in zip(sig["pair"], sig["entry_time"])]
    sig["week"] = sig["entry_time"].dt.strftime("%G-W%V")

    for name, sub in [("all", sig), ("traded", sig[sig.traded]), ("skipped", sig[~sig.traded])]:
        x = sub["net"].to_numpy()
        lo, mid, hi = boot(x, sub["week"].to_numpy())
        print(f"{name:8s} n={len(x):5d} mean={x.mean()*100:+.3f}%  "
              f"95%CI=[{lo*100:+.3f}%, {hi*100:+.3f}%]  P(mean<=0)={(boot(x, sub['week'].to_numpy())[0]):.4f}")

    # difference traded - skipped, bootstrap both independently
    rng = np.random.default_rng(5)
    a = sig[sig.traded]
    b = sig[~sig.traded]
    wa, wb = a["week"].to_numpy(), b["week"].to_numpy()
    ua, ub = np.unique(wa), np.unique(wb)
    ia = {g: np.flatnonzero(wa == g) for g in ua}
    ib = {g: np.flatnonzero(wb == g) for g in wb}
    xa, xb = a["net"].to_numpy(), b["net"].to_numpy()
    diffs = np.empty(4000)
    for k in range(4000):
        pa = rng.choice(ua, size=len(ua), replace=True)
        pb = rng.choice(ub, size=len(ub), replace=True)
        diffs[k] = (np.concatenate([xa[ia[g]] for g in pa]).mean()
                    - np.concatenate([xb[ib[g]] for g in pb]).mean())
    print("diff traded-skipped: mean=%+.3f%% 95%%CI=[%+.3f%%, %+.3f%%]  P(diff<=0)=%.3f"
          % (diffs.mean() * 100, *np.percentile(diffs, [2.5, 97.5]) * 100,
             float((diffs <= 0).mean())))


if __name__ == "__main__":
    main()
