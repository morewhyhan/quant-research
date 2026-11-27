import re, collections
log = '/root/ft_userdata/user_data/logs/freqtrade_f40scaled_live.log'
pats = {
 'missing_candle': re.compile(r'Missing candle', re.I),
 'data_gap': re.compile(r'gap|not contiguous|Dataframe', re.I),
 'ohlcv_err': re.compile(r'_async_get_candle_history', re.I),
 'insufficient': re.compile(r'insufficient', re.I),
 'no_entry': re.compile(r'Not entering|no entry|Does not match', re.I),
 'cooldown': re.compile(r'Cooldown', re.I),
 'entering': re.compile(r'(Long|Short) signal found', re.I),
 'trailing': re.compile(r'Trailing', re.I),
}
cnt = collections.Counter()
samples = collections.defaultdict(list)
with open(log, errors='ignore') as f:
    for line in f:
        for k, p in pats.items():
            if p.search(line):
                cnt[k] += 1
                if len(samples[k]) < 2:
                    samples[k].append(line.strip()[:180])
for k, v in cnt.most_common():
    print("%-14s %5d" % (k, v))
    for s in samples[k]:
        print("      ", s)
