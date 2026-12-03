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
    return df.set_index("date")
fig,axes=plt.subplots(2,1,figsize=(12,7.2))
for ax,(c,lo,hi) in zip(axes,[("ZEC","2025-06-01","2025-06-08"),("MERL","2025-08-10","2025-08-17")]):
    try:
        a=load(OKX,c); b=load(BN,c)
    except Exception as e:
        ax.text(.05,.5,f"{c} 数据缺失: {e}",fontsize=9); continue
    a=a.loc[lo:hi]; b=b.loc[lo:hi]
    ax.plot(a.index,a.close,lw=1.4,label="OKX",c="#b3261e")
    ax.plot(b.index,b.close,lw=1.0,label="币安",c="#1565c0",alpha=.75)
    md=np.nanmean(np.abs(a.close.values-b.close.values)/a.close.values*100)
    ax.set_title(f"{c} 收盘价叠加（{lo} ~ {hi}）  平均绝对偏差 {md:.3f}%",fontsize=11)
    ax.legend(fontsize=9); ax.grid(alpha=.25); ax.tick_params(labelsize=9)
    ax2=ax.twinx(); ax2.set_yticks([]); ax2.set_ylabel("两条线几乎重合",fontsize=9)
fig.suptitle("把两个交易所的同一段行情叠在一起：肉眼分不出差别",fontsize=12)
fig.tight_layout(); fig.savefig(f"{OUT}/k3_overlay.png",dpi=140); plt.close(fig)

# pool overlap
P="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private"
binp=json.load(open("/mnt/d/crypto-data/bin_pools_2025.json"))["pools"]
mn=[f"2025{m:02d}" for m in range(1,13)]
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
