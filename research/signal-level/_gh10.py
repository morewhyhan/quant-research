import os, requests, json
TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
q = """query($owner:String!,$name:String!,$after:String){repository(owner:$owner,name:$name){stargazerCount stargazers(first:100,after:$after){pageInfo{hasNextPage endCursor} totalCount edges{node{login}}}}}
"""
for i in range(4):
    try:
        r=requests.post("https://api.github.com/graphql",json={"query":q,"variables":{"owner":"davidzr","name":"freqtrade-strategies","after":None}},
                        headers={"Authorization":"Bearer "+TOK},timeout=45)
        print("status",r.status_code)
        d=r.json()
        if "errors" in d: print(d["errors"][:1]); break
        s=d["data"]["repository"]["stargazers"]
        print("total", s["totalCount"], "page", len(s["edges"]), "next", s["pageInfo"]["hasNextPage"], s["pageInfo"]["endCursor"])
        print("first5", [e["node"]["login"] for e in s["edges"][:5]])
        print("rate", requests.get("https://api.github.com/rate_limit",headers={"Authorization":"Bearer "+TOK},timeout=30).json()["resources"]["graphql"])
        break
    except Exception as e:
        print("err",type(e).__name__,str(e)[:80])
