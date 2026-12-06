import os, random, subprocess, time
tok = open(os.path.expanduser("~/.gh_token")).read().strip()
lines = [l.split("\t")[0] for l in open("data/all_repos.txt", encoding="utf-8")][5000:5200]
random.seed(1); sample = random.sample(lines, 8)
def run(fn, auth):
    d = "/tmp/tst/" + fn.replace("/", "_")
    subprocess.run(["rm","-rf",d])
    url = ("https://x-access-token:%s@github.com/%s.git" % (tok, fn)) if auth else ("https://github.com/%s.git" % fn)
    t0 = time.time()
    try:
        r = subprocess.run(["git","clone","-q","--depth","1","--filter=blob:none","--no-checkout",url,d], capture_output=True, text=True, timeout=90)
        rc = r.returncode; err = (r.stderr or "").strip().splitlines()[-1][:80] if r.stderr else ""
    except subprocess.TimeoutExpired:
        rc, err = 99, "TIMEOUT"
    subprocess.run(["rm","-rf",d])
    return time.time()-t0, rc, err
for auth in (False, True):
    ts = []
    for fn in sample:
        dt, rc, err = run(fn, auth)
        ts.append(dt)
        if rc: print("  fail", fn, rc, err)
    print("auth=%s n=%d median=%.1fs mean=%.1fs total=%.1fs" % (auth, len(ts), sorted(ts)[len(ts)//2], sum(ts)/len(ts), sum(ts)))
