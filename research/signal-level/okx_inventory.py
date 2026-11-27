"""Inventory the OKX 5m dataset and build a no-lookahead yearly universe."""
from __future__ import annotations

import json
import os
from collections import defaultdict

import numpy as np
import pandas as pd

DATA = "/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx/futures"
OUT = "/mnt/d/crypto-data/sigval/okx_inventory.json"


def main() -> None:
    files = sorted(x for x in os.listdir(DATA) if x.endswith("-5m-futures.feather"))
    print("files:", len(files), flush=True)
    rows = []
    for k, name in enumerate(files, 1):
        stem = name.replace("-5m-futures.feather", "")
        base = stem.split("_")[0]
        try:
            df = pd.read_feather(os.path.join(DATA, name), columns=["date", "close", "volume"])
        except Exception as exc:  # noqa: BLE001
            print("skip", stem, exc, flush=True)
            continue
        if df.empty:
            continue
        df["year"] = df["date"].dt.year
        qv = (df["close"] * df["volume"]).groupby(df["year"]).sum()
        cnt = df.groupby("year").size()
        rows.append({
            "stem": stem,
            "pair": "/".join(stem.split("_")[:2]) + ":USDT",
            "first": str(df["date"].min()),
            "last": str(df["date"].max()),
            "n": int(len(df)),
            "qv": {int(y): float(v) for y, v in qv.items()},
            "cnt": {int(y): int(v) for y, v in cnt.items()},
        })
        if k % 100 == 0:
            print(f"{k}/{len(files)}", flush=True)

    with open(OUT, "w") as fh:
        json.dump(rows, fh)
    print("wrote", OUT, len(rows))


if __name__ == "__main__":
    main()
