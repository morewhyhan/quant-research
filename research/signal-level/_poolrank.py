import pandas as pd,json
v=pd.read_csv('/mnt/d/crypto-data/bin_yearvol.csv')
p=json.load(open('/mnt/d/crypto-data/pools.json'))
STABLE={"USDC","FDUSD","TUSD","DAI","USDP","EUR","BUSD","USDD","PYUSD","USDE","USD1"}
def rankmap(col):
    r=v.sort_values(col,ascending=False).reset_index(drop=True)
    m={}
    for i,b in enumerate(r.base):
        if b in STABLE or any(s in str(b) for s in ["3L","3S","_UP","_DOWN"]): continue
        k=b[4:] if str(b).startswith("1000") else b
        m.setdefault(k,i+1); m.setdefault(b,i+1)
    return m,m
for key,col in [("w25","v2024"),("w26","v2025")]:
    m,_=rankmap(col)
    ranks=sorted(m.get(x,9999) for x in p[key])
    print(key,len(p[key]),"rank min/max/median",ranks[0],ranks[-1],ranks[len(ranks)//2],"超过200名的个数",sum(1 for r in ranks if r>200))
