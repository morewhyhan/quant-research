"""Descriptive cut of the signal pool: branches, exit reasons, holding time, tails."""
from __future__ import annotations

import pandas as pd

S = "/mnt/d/crypto-data/sigval"


def load() -> pd.DataFrame:
    fr = []
    for y in (2024, 2025, 2026):
        d = pd.read_feather(f"{S}/sig_okx_{y}_srv.ft")
        d["year"] = y
        d["entry_time"] = pd.to_datetime(d["entry_time"], utc=True)
        fr.append(d)
    df = pd.concat(fr, ignore_index=True)
    df["tag"] = df["tag"].astype(str).str.strip(",")
    df["side"] = df["side"].astype(str)
    return df


def table(d: pd.DataFrame, by) -> None:
    def agg(g: pd.DataFrame) -> pd.Series:
        x = g["net"]
        w, l = x[x > 0].sum(), x[x < 0].sum()
        return pd.Series({
            "n": len(g), "mean%": x.mean() * 100, "med%": x.median() * 100,
            "win%": (x > 0).mean() * 100,
            "PF": w / abs(l) if l else float("nan"),
            "sum%": x.sum() * 100,
        })
    out = d.groupby(by).apply(agg, include_groups=False).round(3)
    print(out.to_string(), "\n")


def main() -> None:
    df = load()
    print(f"n={len(df)}  total net {df['net'].sum()*100:+.0f}pp  "
          f"mean {df['net'].mean()*100:+.3f}%  median {df['net'].median()*100:+.3f}%")
    print(f"gross win {df.loc[df.net>0,'net'].sum()*100:+.0f}pp  "
          f"gross loss {df.loc[df.net<0,'net'].sum()*100:+.0f}pp\n")
    print("== by tag");            table(df, "tag")
    print("== by tag x year");     table(df, ["tag", "year"])
    print("== by side x year");    table(df, ["side", "year"])
    print("== by reason");         table(df, "reason")
    print("== by year");           table(df, "year")
    df["hold_b"] = pd.cut(df["minutes"] / 5, [-1, 6, 12, 24, 48, 96, 192, 10**6],
                          labels=["<30m", "30-60m", "1-2h", "2-4h", "4-8h", "8-16h", ">16h"])
    print("== by holding time");   table(df, "hold_b")
    df["mae_b"] = pd.cut(df["mae"], [-1, 0.5, 1, 2, 3, 5, 10, 100],
                         labels=["<0.5", "0.5-1", "1-2", "2-3", "3-5", "5-10", ">10"])
    print("== by MAE%");           table(df, "mae_b")
    x = df["net"].sort_values()
    tot_loss = abs(x[x < 0].sum())
    for k in (10, 50, 150, 300):
        print(f"worst {k:>4} signals = {x.head(k).sum()*100:>+8.0f}pp "
              f"({abs(x.head(k).sum())/tot_loss*100:.1f}% of gross loss)")
    print(f"best 10 signals = {x.tail(10).sum()*100:+.0f}pp")


if __name__ == "__main__":
    main()
