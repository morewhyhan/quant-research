import pandas as pd, numpy as np, matplotlib, os, json
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager
font_manager.fontManager.addfont("/mnt/c/Windows/Fonts/msyh.ttc")
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]; plt.rcParams["axes.unicode_minus"]=False
OUT="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/cross-exchange-kline/img"
OKX="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
BN="/mnt/d/crypto-data/binance-um-5m/futures"
def load(d,c):
    df=pd.read_feather(f"{d}/{c}_USDT_USDT-5m-futures.feather")
    df["date"]=pd.to_datetime(df["date"],utc=True)
    return df.set_index("date").sort_index()
fig,axes=plt.subplots(2,1,figsize=(12,7.4))
for ax,c in zip(axes,["ZEC","MERL"]):
    a=load(OKX,c); b=load(BN,c)
    idx=a.index.intersection(b.index)
    t0=idx[int(len(idx)*0.45)]; t1=t0+pd.Timedelta(days=7)
    aa=a.loc[t0:t1]; bb=b.loc[t0:t1]
    ax.plot(aa.index,aa.close,lw=1.6,label="OKX",c="#b3261e")
    ax.plot(bb.index,bb.close,lw=1.0,label="币安",c="#1565c0",alpha=.8)
    md=np.mean(np.abs(aa.close.values-bb.close.values)/aa.close.values*100)
    ax.set_title(f"{c} 收盘价叠加（{t0:%Y-%m-%d} ~ {t1:%Y-%m-%d}）  平均绝对偏差 {md:.3f}%",fontsize=11)
    ax.legend(fontsize=9); ax.grid(alpha=.25); ax.tick_params(labelsize=9)
fig.suptitle("把两个交易所的同一段行情叠在一起：肉眼分不出差别",fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/k3_overlay.png",dpi=140); plt.close(fig)

P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
binp=json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
both=[];oo=[];bo=[];okn=[];bnn=[]
for m in range(1,13):
    okx=[p.split("/")[0] for p in json.load(open(f"{P}/cfg_20025_M{m:02d}.json"))["exchange"]["pair_whitelist"]]
    bn=binp[f"2025{m:02d}"]
    inter=set(okx)&set(bn)
    both.append(len(inter)); oo.append(len(set(okx)-set(bn))); bo.append(len(set(bn)-set(okx)))
    okn.append(len(okx)); bnn.append(len(bn))
x=np.arange(12)
fig,ax=plt.subplots(figsize=(11,4.4))
ax.bar(x,both,color="#2f7d32",label="两个交易所都进榜")
ax.bar(x,oo,bottom=both,color="#b3261e",label="只有 OKX 有")
ax.bar(x,bo,bottom=np.array(both)+np.array(oo),color="#1565c0",label="只有币安有")
ax.set_xticks(x); ax.set_xticklabels([f"25-{m:02d}" for m in range(1,13)])
ax.set_ylabel("前 200 币池的构成（个）")
ax.set_title("每月都取「前 200」，但两边名单只有约一半重叠（Jaccard 0.32~0.45）",fontsize=11)
ax.legend(fontsize=9); ax.grid(alpha=.25,axis="y")
fig.tight_layout(); fig.savefig(f"{OUT}/k4_pool.png",dpi=140); plt.close(fig)
json.dump({"both":both,"okx_only":oo,"bn_only":bo,"okx_n":okn,"bn_n":bnn},open("/mnt/d/crypto-data/pool_overlap.json","w"))
print("ok")
