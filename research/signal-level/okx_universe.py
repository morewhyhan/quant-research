"""Build a no-lookahead OKX yearly universe: full coverage + prior-year liquidity."""
from __future__ import annotations

import json

import pandas as pd

INV = "/mnt/d/crypto-data/sigval/okx_inventory.json"
OUT = "/mnt/d/crypto-data/sigval/pairs_okx_{}.json"
CAP = 150
MIN_N = 0.95


def main() -> None:
    rows = json.load(open(INV))
    df = pd.DataFrame(rows)
    print(f"pairs={len(df)}")
    for y in range(2021, 2027):
        expected = (366 if y % 4 == 0 else 365) * 288
        ok = df[df["cnt"].apply(lambda c: c.get(y, 0) >= MIN_N * expected)].copy()
        prev = {r["pair"]: r["qv"].get(str(y - 1), 0.0) for r in rows}
        ok["prev_qv"] = ok["pair"].map(prev)
        ok = ok[ok["prev_qv"] > 0].sort_values("prev_qv", ascending=False).head(CAP)
        names = ok["pair"].tolist()
        json.dump(names, open(OUT.format(y), "w"), indent=0)
        print(f"{y}: full-coverage {int((df['cnt'].apply(lambda c: c.get(y, 0) >= MIN_N * expected)).sum())}  "
              f"with prev-year liquidity {len(ok)}  top={names[:3]}")
        if len(ok):
            print("   qv range: %.0f .. %.0f USDT" % (ok["prev_qv"].min(), ok["prev_qv"].max()))


if __name__ == "__main__":
    main()
