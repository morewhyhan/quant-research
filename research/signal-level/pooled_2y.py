"""Pooled 2025+2026 block: cluster bootstrap CI + signal-vs-random diff."""
import numpy as np, pandas as pd
S = "/mnt/d/crypto-data/sigval"
def load(p):
    d = pd.read_feather(p); d["entry_time"] = pd.to_datetime(d["entry_time"], utc=True)
    d["week"] = d["entry_time"].dt.strftime("%G-W%V"); return d
sig = pd.concat([load(f"{S}/sig_okx_{y}_srv.ft") for y in (2025, 2026)], ignore_index=True)
ctl = pd.concat([load(f"{S}/ctrl_okx_{y}_srv.ft") for y in (2025, 2026)], ignore_index=True)
def boot_mean(x, groups, n=4000, seed=7):
    rng = np.random.default_rng(seed)
    uniq, inv = np.unique(groups, return_inverse=True)
    b = [np.flatnonzero(inv == i) for i in range(len(uniq))]
    m = np.array([np.concatenate([x[b[i]] for i in rng.integers(0, len(uniq), len(uniq))]).mean() for _ in range(n)])
    return np.percentile(m, [2.5, 97.5])
x = sig["net"].to_numpy(); w, l = x[x>0], x[x<0]
se = x.std(ddof=1)/np.sqrt(len(x))
lo, hi = boot_mean(x, sig["week"].to_numpy())
print(f"2025+2026 signal: n={len(x)} mean={x.mean()*100:+.4f}% PF={w.sum()/abs(l.sum()):.3f} t={x.mean()/se:.2f} CI=[{lo*100:+.3f}%,{hi*100:+.3f}%] win={(x>0).mean()*100:.1f}%")
# months positive
m = sig.groupby(sig["entry_time"].dt.to_period("M"))["net"].mean()
print(f"months={len(m)} positive={int((m>0).sum())} worst={m.min()*100:+.2f}%")
# diff vs ctrl with independent bootstrap
rng = np.random.default_rng(13); diffs = np.empty(3000)
for i in range(3000):
    sv = sig.sample(len(sig), replace=True, random_state=int(rng.integers(1e9)))["net"].mean()
    cv = ctl.sample(len(ctl), replace=True, random_state=int(rng.integers(1e9)))["net"].mean()
    diffs[i] = sv - cv
o = (x.mean() - ctl["net"].mean())*100
print(f"diff={o:+.4f}pp CI=[{np.percentile(diffs,2.5)*100:+.3f},{np.percentile(diffs,97.5)*100:+.3f}] P(<=0)={(diffs<=0).mean():.3f}")
print(f"ctrl 2025+2026: n={len(ctl)} mean={ctl['net'].mean()*100:+.4f}%")
