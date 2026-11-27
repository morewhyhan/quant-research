import importlib.util, sys, pandas as pd, numpy as np
spec=importlib.util.spec_from_file_location("m","/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_arb_sim.py")
# 直接复用函数，但避免执行主循环：重新定义
exec(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/research/signal-level/_arb_sim.py").read().split("rows=[]")[0])

COINS=["BTCUSDT","ETHUSDT","SOLUSDT","DOGEUSDT"]
print("=== 杠杆敏感性（借币成本 8%/年，2025）===")
print("%-8s %6s %8s %8s %8s" % ("币","杠杆","净收益","最大回撤","资金费"))
for s in COINS:
    for k in [1,2,3,5]:
        r=run(s,k=k)
        print("%-8s %5.1fx %7.2f%% %7.2f%% %8.2f" % (s,k,r["ret"]*100,r["mdd"]*100,r["fund"]))
    print()
print("=== 借币成本敏感性（3x）===")
for s in COINS:
    for b in [0.04,0.06,0.08,0.10]:
        r=run(s,k=3,borrow=b)
        print("%-8s 借 %4.1f%%  净收益 %+7.2f%%  DD %5.2f%%" % (s,b*100,r["ret"]*100,r["mdd"]*100))
    print()
print("=== PF 口径（1x，2025）===")
for s in COINS:
    r=run(s)
    eq=r["eq"]
    d=eq.diff().dropna()
    m=eq.resample("MS").last().diff().dropna()
    f8=None
    print("%-8s 日PF %5.2f (胜日 %.0f%%, 最差日 %+.2f%%)  月PF %5.2f (胜月 %.0f/%d, 最差月 %+.2f%%)" % (
        s, r["pf"], r["win"]*100, r["worst"]*100,
        m[m>0].sum()/abs(m[m<0].sum()) if (m<0).any() else float("inf"),
        (m>0).sum(), len(m), m.min()/1000*100))
