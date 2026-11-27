import pandas as pd,os,json
v=pd.read_csv('/mnt/d/crypto-data/bin_yearvol.csv')
print(v.columns.tolist(), v.shape)
d25=set(os.listdir('/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures'))
d26=set(os.listdir('/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_pool/futures'))
have25={x.replace('_USDT_USDT.feather','') for x in d25}
have26={x.replace('_USDT_USDT.feather','') for x in d26}
for yr,have,lab in [(2024,have25,'2025跑'),(2025,have26,'2026跑')]:
    col=[c for c in v.columns if str(yr) in c]
    print('year col',col)
    s=v.sort_values(col[0],ascending=False)
    top=s.head(200)
    syms=top.iloc[:,0].tolist()
    ok=[x for x in syms if x in have]
    print(lab,'top200=%d 有数据=%d 缺=%d'%(len(syms),len(ok),len(syms)-len(ok)))
    print('  缺的前10:',[x for x in syms if x not in have][:10])
