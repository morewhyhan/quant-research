import json, re
c = json.load(open('/root/ft_userdata/user_data/config.json'))
ex = c.get('exchange', {})
wl = ex.get('pair_whitelist') or []
print("whitelist size", len(wl))
print("BTC in whitelist:", [p for p in wl if 'BTC' in p])
print("pairlists:", c.get('pairlists'))
print("timeframe:", c.get('timeframe'), "trading_mode:", c.get('trading_mode'))
log = '/root/ft_userdata/user_data/logs/freqtrade_f40scaled_live.log'
pat = re.compile(r'(not available|No data for|BTC)', re.I)
hits = {}
n = 0
samples = []
with open(log, errors='ignore') as f:
    for line in f:
        m = pat.search(line)
        if m:
            n += 1
            k = line[line.find(' - ')+3:][:110] if ' - ' in line else line[:110]
            hits[k] = hits.get(k, 0) + 1
            if len(samples) < 8:
                samples.append(line.strip()[:200])
print("matching lines:", n)
for k, v in sorted(hits.items(), key=lambda x: -x[1])[:8]:
    print(v, k)
for s in samples:
    print("SAMPLE", s)
