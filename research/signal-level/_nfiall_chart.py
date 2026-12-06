import json, zipfile, glob, os
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for p in ("/mnt/c/Windows/Fonts/msyh.ttc","/mnt/c/Windows/Fonts/simhei.ttf"):
    if os.path.exists(p):
        fm.fontManager.addfont(p); break
plt.rcParams["font.sans-serif"]=["Microsoft YaHei","SimHei","DejaVu Sans"]
plt.rcParams["axes.unicode_minus"]=False

z = sorted(glob.glob("/mnt/d/crypto-data/bt_nfi_all/backtest-result-*.zip"))[-1]
with zipfile.ZipFile(z) as zf:
    name=[n for n in zf.namelist() if n.endswith(".json") and "meta" not in n][0]
    s=json.loads(zf.read(name))["strategy"]["NostalgiaForInfinityV56"]
t=pd.DataFrame(s["trades"])
for c in ("open_date","close_date"): t[c]=pd.to_datetime(t[c],utc=True)
t=t.sort_values("close_date").reset_index(drop=True)
eq=1000+t.profit_abs.cumsum(); peak=eq.cummax(); dd=(eq/peak-1)*100
years=[2020,2021,2022,2023,2024,2025,2026]
rets=[11.5,142.2,-7.0,17.9,16.7,2.3,1.8]
rets20=[10.0,349.0,-17.8,56.2,63.3,7.2,6.4]

fig,(ax1,ax2)=plt.subplots(2,1,figsize=(13,9),height_ratios=[2.1,1])
ax1.plot(t.close_date, eq, color="#c0392b", lw=1.6, label="账户权益（固定 200 USDT/笔，5 仓）")
ax1.set_yscale("log")
ax1.axhline(1000, color="gray", ls=":", lw=1)
ax1.set_ylabel("账户权益（USDT，对数）")
ax1.set_title("NFI V56 全历史（币安 10 主流币、5 仓、每笔 200）：2020-09 → 2026-10  1000 → 3625（+262%）  最大回撤 -14.3%")
ax1.legend(loc="upper left")
ax1.grid(alpha=.3, which="both")
ax1.annotate("1000", xy=(t.close_date.iloc[0], 1000), xytext=(6,-14), textcoords="offset points", fontsize=9)
ax1.annotate("3625", xy=(t.close_date.iloc[-1], 3625), xytext=(-40,10), textcoords="offset points", fontsize=9, color="#c0392b")
for y in years[1:]:
    ax1.axvline(pd.Timestamp(f"{y}-01-01", tz="UTC"), color="gray", lw=.5, alpha=.35)

w=0.38; x=np.arange(len(years))
b1=ax2.bar(x-w/2, rets, w, color="#2c7fb8", label="固定 200（回测原口径）")
for i,v in enumerate(rets):
    ax2.text(i-w/2, v+(6 if v>=0 else -4), f"{v:+.1f}%", ha="center", va="bottom" if v>=0 else "top", fontsize=8.5, color="#1b4f72")
b2=ax2.bar(x+w/2, rets20, w, color="#e67e22", label="按权益 20% 复利（模拟）")
for i,v in enumerate(rets20):
    ax2.text(i+w/2, v+(6 if v>=0 else -4), f"{v:+.0f}%", ha="center", va="bottom" if v>=0 else "top", fontsize=8.5, color="#a04000")
ax2.set_xticks(x); ax2.set_xticklabels([str(y) for y in years])
ax2.axhline(0, color="black", lw=.8)
ax2.set_ylabel("当年收益率 %"); ax2.grid(axis="y", alpha=.3)
ax2.legend(loc="upper right")
ax2.set_title("逐年收益：全部利润来自 2021；2022 为负，2023–2024 尚可，2025–2026 基本走平")
plt.tight_layout()
out="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/nfi-v56/img"
os.makedirs(out, exist_ok=True)
plt.savefig(out+"/f1_full_history.png", dpi=140)
print("saved", out+"/f1_full_history.png", len(t))
