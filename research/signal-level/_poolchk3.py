import pandas as pd,os
v=pd.read_csv('/mnt/d/crypto-data/bin_yearvol.csv')
def h(d):
    return {x.replace('-5m-futures.feather','').replace('_USDT_USDT','') for x in os.listdir(d) if x.endswith('-5m-futures.feather')}
h25=h('/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2025_full_server_archive/futures')
h26=h('/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/okx_2026_pool/futures')
print(len(h25),len(h26))
for col,have,lab in [('v2024',h25,'2025跑'),('v2025',h26,'2026跑')]:
    s=v.sort_values(col,ascending=False).head(200)
    syms=s.base.tolist()
    ok=[x for x in syms if x in have]
    miss=[x for x in syms if x not in have]
    print('%s: 前200 有数据 %d 缺 %d'%(lab,len(ok),len(miss)))
    print('  缺:',miss[:12])
