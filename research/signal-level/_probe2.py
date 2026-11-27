import json,zipfile,glob
z=sorted(glob.glob("/mnt/d/crypto-data/bt_fin_2026/*.zip"))[-1]
print(z)
with zipfile.ZipFile(z) as f:
    names=f.namelist(); print(names)
    d=json.loads(f.read(names[0]))
print(list(d.keys()))
st=d.get("strategy",{})
print(list(st.keys())[:20])
cfg=st.get("exchange",{})
wl=cfg.get("pair_whitelist") or st.get("pair_whitelist")
print(type(wl), len(wl) if wl else None, (wl or [])[:5])
print(len(d["strategy"]["trades"]))
print(list(d["strategy"]["trades"][0].keys()))
