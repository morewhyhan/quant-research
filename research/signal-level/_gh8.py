import os, requests, json, time
TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
def g(url, acc="application/vnd.github+json"):
    H={"Authorization":"Bearer "+TOK,"Accept":acc}
    for i in range(4):
        try:
            r=requests.get(url,headers=H,timeout=45); return r.status_code, r
        except Exception as e:
            time.sleep(2)
    return 0, None
st,r=g("https://api.github.com/repos/davidzr/freqtrade-strategies")
d=r.json()
print({k:d.get(k) for k in ["full_name","private","archived","disabled","fork","is_template","visibility","stargazers_count","forks_count","has_issues"]})
for acc in ["application/vnd.github+json","application/vnd.github.star+json","application/json"]:
    st,r=g("https://api.github.com/repos/davidzr/freqtrade-strategies/stargazers?per_page=5",acc)
    print(acc, st, (r.text[:80] if r is not None else ""))
st,r=g("https://api.github.com/user/starred/davidzr/freqtrade-strategies")
print("check star", st, (r.text[:80] if r is not None else ""))
