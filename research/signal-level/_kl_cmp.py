import os, json, numpy as np, pandas as pd
OKX="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures"
BN="/mnt/d/crypto-data/binance-um-5m/futures"
COINS=["ZEC","SPK","WLFI","AIXBT","MOODENG","ACT","ASTER","ANIME","MERL","XPL","TURBO","LPT","AGLD","BOME"]
GROUP={"ZEC":"best","SPK":"best","WLFI":"best","AIXBT":"best",
       "MOODENG":"worst","ACT":"worst","ASTER":"worst","ANIME":"worst",
       "MERL":"mid","XPL":"mid","TURBO":"mid","LPT":"mid","AGLD":"mid","BOME":"mid"}
LO=pd.Timestamp("2025-01-01",tz="UTC"); HI=pd.Timestamp("2026-01-01",tz="UTC")
def load(p):
    df=pd.read_feather(p, columns=["date","open","high","low","close","volume"])
    df=df[(df.date>=LO)&(df.date<HI)].copy()
    df["date"]=pd.to_datetime(df.date,utc=True)
    return df.sort_values("date").drop_duplicates("date").set_index("date")
rows=[]
for c in COINS:
    okp=f"{OKX}/{c}_USDT_USDT-5m-futures.feather"; bnp=f"{BN}/{c}_USDT_USDT-5m-futures.feather"
    if not (os.path.exists(okp) and os.path.exists(bnp)):
        print("MISSING", c, os.path.exists(okp), os.path.exists(bnp)); continue
    o=load(okp); b=load(bnp)
    j=o.join(b, how="inner", lsuffix="_o", rsuffix="_b")
    n=len(j)
    px=j.close_o
    dclose=(j.close_b-j.close_o).abs()/px
    ret_o=j.close_o.pct_change(); ret_b=j.close_b.pct_change()
    rng_o=(j.high_o-j.low_o)/px; rng_b=(j.high_b-j.low_b)/px
    up_o=(j.high_o-j[["open_o","close_o"]].max(axis=1))/px
    dn_o=((j[["open_o","close_o"]].min(axis=1)-j.low_o))/px
    up_b=(j.high_b-j[["open_b","close_b"]].max(axis=1))/px
    dn_b=((j[["open_b","close_b"]].min(axis=1)-j.low_b))/px
    hi_ext=(j.high_b-j.high_o)/px; lo_ext=(j.low_b-j.low_o)/px
    vol_o=(j.volume_o*j.close_o); vol_b=(j.volume_b*j.close_b)
    sp_o=(ret_o.abs()>=0.02); sp_b=(ret_b.abs()>=0.02)
    rows.append(dict(coin=c, group=GROUP[c], bars=n,
        cov_o=len(o), cov_b=len(b),
        dclose_bp=dclose.mean()*1e4, dclose_p99_bp=dclose.quantile(0.99)*1e4, dclose_max_pct=dclose.max()*100,
        ret_corr=ret_o.corr(ret_b),
        sd_o_bp=ret_o.std()*1e4, sd_b_bp=ret_b.std()*1e4,
        rng_o_bp=rng_o.mean()*1e4, rng_b_bp=rng_b.mean()*1e4, rng_ratio=rng_b.mean()/rng_o.mean(),
        rng2_o=(rng_o>=0.02).mean()*100, rng2_b=(rng_b>=0.02).mean()*100,
        rng4_o=(rng_o>=0.04).mean()*100, rng4_b=(rng_b>=0.04).mean()*100,
        upwick_o_bp=up_o.mean()*1e4, upwick_b_bp=up_b.mean()*1e4,
        dnwick_o_bp=dn_o.mean()*1e4, dnwick_b_bp=dn_b.mean()*1e4,
        hi_ext_mean_bp=hi_ext.mean()*1e4, lo_ext_mean_bp=lo_ext.mean()*1e4,
        hi_ext_gt1pct=(hi_ext>=0.01).mean()*100, lo_ext_gt1pct=((lo_ext<=-0.01)).mean()*100,
        sp2_o=sp_o.mean()*100, sp2_b=sp_b.mean()*100,
        sp2_only_b=((sp_b)&(~sp_o)).sum(), sp2_only_o=((sp_o)&(~sp_b)).sum(),
        vol_med_bn_musd=vol_b.median()/1e6, vol_med_ok_musd=vol_o.median()/1e6,
        zero_vol_b_pct=(j.volume_b<=0).mean()*100, zero_vol_o_pct=(j.volume_o<=0).mean()*100,
        vol_logcorr=np.log1p(vol_o).corr(np.log1p(vol_b)),
        vol_ratio_total=vol_b.sum()/vol_o.sum(),
    ))
    print("done", c, n, flush=True)
df=pd.DataFrame(rows)
df.to_csv("/mnt/d/crypto-data/kl_compare.csv", index=False)
pd.set_option("display.width",250)
print(df[["coin","group","bars","dclose_bp","dclose_p99_bp","ret_corr","sd_o_bp","sd_b_bp","rng_ratio","rng2_o","rng2_b","hi_ext_mean_bp","lo_ext_mean_bp","hi_ext_gt1pct","sp2_only_b","sp2_only_o","vol_med_bn_musd","vol_logcorr"]].round(2).to_string())
print("\nGROUP MEANS")
print(df.groupby("group")[["dclose_bp","ret_corr","sd_o_bp","sd_b_bp","rng_ratio","rng2_o","rng2_b","hi_ext_mean_bp","lo_ext_mean_bp","hi_ext_gt1pct","sp2_only_b","sp2_only_o","vol_med_bn_musd","vol_logcorr"]].mean().round(2).to_string())
