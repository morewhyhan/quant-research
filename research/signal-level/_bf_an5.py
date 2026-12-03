import pandas as pd
t=pd.read_csv("/mnt/d/crypto-data/bt_bhist/trades.csv.gz",parse_dates=["close_date"],dtype={"month":str})
t=t.sort_values("close_date")
t["equity"]=1000+t.profit_abs.cumsum()
ye=t.groupby(t.close_date.dt.year).agg(n=("profit_abs","size"), pnl=("profit_abs","sum"), end=("equity","last"))
prev=1000.0
rows=[]
for y,r in ye.iterrows():
    rows.append((y,int(r.n),round(r.pnl,2),round(r.pnl/1000*100,1), round(r.end,1), round((r.end/prev-1)*100,1)))
    prev=r.end
out=pd.DataFrame(rows,columns=["year","n","pnl","ret_on_1000_pct","end_equity","ret_chain_pct"])
print(out.to_string(index=False))
print("\ntotal %.1f%%  end %.1f" % ((4069.30/1000-1)*100, 4069.30))
# monthly returns yearly sums of monthly pct (compounded within year, chain basis)
m=t.groupby(t.close_date.dt.to_period("M")).profit_abs.sum()
print("\nbest/worst month USDT: %.1f / %.1f" % (m.max(), m.min()))
