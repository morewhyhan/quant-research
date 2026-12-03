import os, requests, time
TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"Authorization":"Bearer "+TOK,"Accept":"application/vnd.github+json"}
for url in ["https://api.github.com/repos/davidzr/freqtrade-strategies/stargazers?per_page=100&page=1",
            "https://api.github.com/repos/davidzr/freqtrade-strategies/stargazers?per_page=100&page=6"]:
    for i in range(3):
        try:
            r=requests.get(url,headers=H,timeout=45)
            print(url.split("page=")[-1], "status", r.status_code, "len", len(r.json()) if r.status_code==200 else r.text[:100])
            break
        except Exception as e:
            print("err",type(e).__name__); time.sleep(2)
