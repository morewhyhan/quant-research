import glob,json,zipfile,os
z=sorted(glob.glob("/mnt/d/crypto-data/bt_fx200/y25M01/*.zip"))[-1]
print(os.path.basename(z))
with zipfile.ZipFile(z) as f:
    print(f.namelist())
    d=json.loads(f.read([n for n in f.namelist() if n.endswith(".json")][0]))
print(list(d.keys()))
print(list(d["strategy"].keys())[:20])
