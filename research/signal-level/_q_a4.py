import glob,os,collections
d="/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2024_2025_mtf/futures"
fs=glob.glob(d+"/*.feather")
c=collections.Counter(os.path.basename(f).split("-",1)[1] for f in fs)
for k,v in c.most_common(): print(k,v)
print("sample:",[os.path.basename(f) for f in fs[:3]])
