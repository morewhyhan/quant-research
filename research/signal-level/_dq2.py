
import pandas as pd,numpy as np,glob,os
pool="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_pool/futures/"
rows=[]
for f in sorted(glob.glob(pool+"*.feather")):
    s=os.path.basename(f).split("-")[0].replace("_USDT_USDT","")
    d=pd.read_feather(f).sort_values("date")
    d=d.iloc[1:]                       # 跳过上市第一根
    if len(d)<10: continue
    j=d.close.pct_change().abs()
    i=j.idxmax()
    rows.append((s,d.loc[i,"date"],j.loc[i]*100,d.close.iloc[0]))
df=pd.DataFrame(rows,columns=["sym","when","jump","first"])
print("最大跳变的日期分布：")
print(df.when.dt.strftime("%Y-%m").value_counts().sort_index().to_string())
print("\n跳变>15% 的币里，日期集中在：")
print(df[df.jump>15].when.dt.strftime("%Y-%m-%d").value_counts().head(10).to_string())
print("\n样本：",df.sort_values("jump",ascending=False).head(6).to_string(index=False))
