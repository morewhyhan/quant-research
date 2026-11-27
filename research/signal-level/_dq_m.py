import pandas as pd,glob,os
for m in ["M01","M08","M09","M10","M12"]:
    tot=0;n=0;gaps=0
    for f in glob.glob(f"/mnt/d/crypto-data/v3m25/{m}/futures/*-5m-futures.feather"):
        df=pd.read_feather(f,columns=["date"])
        tot+=len(df);n+=1
    print(m,"coins",n,"rows",tot,"avg",tot//max(n,1))
print("--- 2026")
for m in ["M02","M03","M09","M10"]:
    tot=0;n=0
    for f in glob.glob(f"/mnt/d/crypto-data/union_m/{m}/futures/*-5m-futures.feather"):
        df=pd.read_feather(f,columns=["date"]); tot+=len(df);n+=1
    print(m,"coins",n,"rows",tot,"avg",tot//max(n,1))