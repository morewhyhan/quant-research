import glob,os,pandas as pd,collections
d="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2024_2025_mtf/futures"
fs=glob.glob(d+"/*.feather")
print("files",len(fs))
sfx=collections.Counter()
for f in fs:
    b=os.path.basename(f); sfx[b.split("-",1)[1]]+=1
print(sfx.most_common(6))
# sample
for f in fs[:1]+[x for x in fs if "5m" in x][:1]:
    x=pd.read_feather(f,columns=["date","close","volume"])
    print(os.path.basename(f), x.shape, x.date.min(), x.date.max())
