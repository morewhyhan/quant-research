import json, time, os, requests
CID = "178c6fc778ccc68e1d6a"
H = {"Accept": "application/json"}

def req(url, data=None, tries=8):
    last = None
    for i in range(tries):
        try:
            if data is None:
                return requests.post(url, headers=H, timeout=30)
            return requests.post(url, data=data, headers=H, timeout=30)
        except Exception as e:
            last = e; time.sleep(2 + 2 * i)
    raise last

r = req("https://github.com/login/device/code", {"client_id": CID, "scope": ""})
d = r.json()
print("CODE:", d["user_code"], flush=True)
print("URL:", d["verification_uri"], flush=True)
interval = d.get("interval", 5); dev = d["device_code"]
deadline = time.time() + 900
while time.time() < deadline:
    time.sleep(interval)
    try:
        p = req("https://github.com/login/oauth/access_token",
                {"client_id": CID, "device_code": dev,
                 "grant_type": "urn:ietf:params:oauth:grant-type:device_code"}).json()
    except Exception as e:
        print("poll retry:", type(e).__name__, flush=True); continue
    if "access_token" in p:
        tok = p["access_token"]
        open(os.path.expanduser("~/.gh_token"), "w").write(tok)
        os.chmod(os.path.expanduser("~/.gh_token"), 0o600)
        u = req("https://api.github.com/user", {"x": "1"}) if False else requests.get(
            "https://api.github.com/user", headers={"Authorization": "Bearer " + tok}, timeout=30)
        print("AUTHORIZED as", u.json().get("login"), flush=True)
        break
    e = p.get("error")
    if e == "authorization_pending": continue
    if e == "slow_down": interval += 5; continue
    print("ERROR", e, p.get("error_description"), flush=True); break
else:
    print("TIMEOUT", flush=True)
