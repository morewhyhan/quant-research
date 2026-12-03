import json, time, os, requests
TOK = open(os.path.expanduser("~/.gh_token")).read().strip()
H = {"Authorization": "Bearer " + TOK, "Accept": "application/vnd.github+json"}

def get(path, tries=6):
    for i in range(tries):
        try:
            r = requests.get("https://api.github.com" + path, headers=H, timeout=40)
            if r.status_code in (200, 404):
                return r.status_code, r.json()
            if r.status_code == 403 and "rate limit" in r.text.lower():
                reset = int(r.headers.get("X-RateLimit-Reset", 0))
                wait = max(5, reset - int(time.time()) + 2)
                print("rate limited, sleep", wait, flush=True); time.sleep(min(wait, 900)); continue
        except Exception as e:
            print("retry", i, type(e).__name__, flush=True)
        time.sleep(2 + 2 * i)
    return 0, None

s, d = get("/repos/davidzr/freqtrade-strategies")
print("seed status", s)
if d:
    for k in ["full_name","stargazers_count","forks_count","subscribers_count","description","language","created_at","pushed_at","size"]:
        print(" ", k, "=", d.get(k))
    print("  owner:", d.get("owner",{}).get("login"))
