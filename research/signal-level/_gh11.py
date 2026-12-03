import os, requests, re, time
TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
H={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36","Accept":"text/html"}
for u in ["https://github.com/davidzr/freqtrade-strategies/stargazers"]:
    for i in range(3):
        try:
            r=requests.get(u,headers=H,timeout=45)
            print(u,"status",r.status_code,"len",len(r.text))
            html=r.text
            print("has 'users starred'", "starred this repository" in html)
            names=re.findall(r'data-hovercard-url="/users/([A-Za-z0-9_.-]+)/hovercard"', html)
            print("hovercard users:", len(names), names[:10])
            print("snippet:", re.sub(r"\s+"," ",html)[:300])
            break
        except Exception as e:
            print("err",type(e).__name__); time.sleep(2)
q='{repository(owner:"davidzr",name:"freqtrade-strategies"){stargazerCount stargazers(first:1){totalCount}}}'
try:
    r=requests.post("https://api.github.com/graphql",json={"query":q},headers={"Authorization":"Bearer "+TOK},timeout=45)
    print("gql",r.status_code,r.text[:300])
except Exception as e: print("gql err",type(e).__name__)
