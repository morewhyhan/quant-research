import glob,os,collections,pandas as pd
for d in ["okx_2024","okx_2025_full_server_archive","okx_12m_archive","okx_2026_combined"]:
    p=f"/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/{d}/futures"
    fs=glob.glob(p+"/*.feather")
    c=collections.Counter(os.path.basename(f).split("-",1)[1] for f in fs)
    print(d,len(fs),dict(c))
    f5=[f for f in fs if "5m-futures" in f]
    if f5:
        x=pd.read_feather(f5[0],columns=["date"])
        print("   sample5m",os.path.basename(f5[0]),x.date.min(),x.date.max(),len(x))
