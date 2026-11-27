import glob, os, pandas as pd
for f in sorted(glob.glob("/tmp/fr2/*.csv")):
    d=pd.read_csv(f); r=d.last_funding_rate.astype(float)
    ann=(r*(24/d.funding_interval_hours.astype(float))*365).mean()
    print("%-9s 年化 %+6.1f%%  负比例 %2.0f%%  n=%d" % (os.path.basename(f).split("-")[0], ann*100, 100*(r<0).mean(), len(d)))
