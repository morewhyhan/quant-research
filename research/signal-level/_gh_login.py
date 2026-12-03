import json, time, os, requests
CID = "178c6fc778ccc68e1d6a"  # GitHub CLI (gh) public OAuth app id
H = {"Accept": "application/json"}
r = requests.post("https://github.com/login/device/code",
                  data={"client_id": CID, "scope": ""}, headers=H, timeout=30)
r.raise_for_status(); d = r.json()
print("CODE:", d["user_code"], flush=True)
print("URL:", d["verification_uri"], flush=True)
interval = d.get("interval", 5); dev = d["device_code"]
deadline = time.time() + 900
while time.time() < deadline:
    time.sleep(interval)
    p = requests.post("https://github.com/login/oauth/access_token",
                      data={"client_id": CID, "device_code": dev,
                            "grant_type": "urn:ietf:params:oauth:grant-type:device_code"},
                      headers=H, timeout=30).json()
    if "access_token" in p:
        tok = p["access_token"]
        path = os.path.expanduser("~/.gh_token")
        open(path, "w").write(tok); os.chmod(path, 0o600)
        u = requests.get("https://api.github.com/user",
                         headers={"Authorization": "Bearer " + tok}, timeout=30)
        print("AUTHORIZED as", u.json().get("login"), "scopes:", p.get("scope"), flush=True)
        break
    e = p.get("error")
    if e == "authorization_pending": continue
    if e == "slow_down": interval += 5; continue
    print("ERROR", e, p.get("error_description"), flush=True); break
else:
    print("TIMEOUT waiting for authorization", flush=True)
