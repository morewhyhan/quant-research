import os, requests, json
TOK=open(os.path.expanduser("~/.gh_token")).read().strip()
q = """query($owner:String!,$name:String!){repository(owner:$owner,name:$name){stargazerCount stargazers(first:5){pageInfo{hasNextPage endCursor} totalCount edges{node{login}}}}}}"""
for i in range(4):
    try:
        r=requests.post("https://api.github.com/graphql",json={"query":q,"variables":{"owner":"davidzr","name":"freqtrade-strategies"}},
                        headers={"Authorization":"Bearer "+TOK},timeout=45)
        print("status",r.status_code); print(r.text[:400]); break
    except Exception as e:
        print("err",type(e).__name__)
