import os, sys, json
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import signal_lab as sl

# the exported freqtrade run used GATED_DYNAMIC_RECOVERY (divisor 2.0)
sl.RECOVERY_DIVISOR = 2.0

DATA = '/mnt/d/crypto-data/align/okx/futures'
BTC = os.path.join(DATA, 'BTC_USDT_USDT-5m-futures.feather')
WARM = 400
start = pd.Timestamp('2025-01-01', tz='UTC')
end = pd.Timestamp('2026-02-01', tz='UTC')
warm = start - pd.Timedelta(minutes=5*WARM)

ft = pd.read_csv('/mnt/d/crypto-data/sigval/ft_okx_2025.csv')
ft['open_date'] = pd.to_datetime(ft['open_date'], utc=True)
ft['close_date'] = pd.to_datetime(ft['close_date'], utc=True)
print('ft trades', len(ft), 'reasons', ft['exit_reason'].value_counts().to_dict())

def stem(pair):
    base = pair.split('/')[0]
    return base + '_USDT_USDT'

cache = {}
def load(st):
    if st in cache: return cache[st]
    p = os.path.join(DATA, st + '-5m-futures.feather')
    if not os.path.exists(p):
        cache[st] = None; return None
    df = pd.read_feather(p)
    df = df[(df['date'] >= warm) & (df['date'] < end)].reset_index(drop=True)
    ret = sl.__dict__  # noqa
    cache[st] = df
    return df

def btc_ret24(dates):
    b = pd.read_feather(BTC)[['date','close']].sort_values('date')
    b = b.set_index('date')['close'].pct_change(288).shift(1)
    return b.reindex(dates)

rows = []
for pair, g in ft.groupby('pair'):
    st = stem(pair)
    df = load(st)
    if df is None:
        print('missing data', pair); continue
    ret = btc_ret24(pd.DatetimeIndex(df['date']))
    state = sl.prepare(df, ret)
    cols = state['cols']
    n = len(df)
    idx = pd.Series(np.arange(n), index=pd.DatetimeIndex(df['date']))
    for _, t in g.iterrows():
        if t['open_date'] not in idx.index:
            rows.append({'pair': pair, 'status': 'nodata'}); continue
        j0 = int(idx.loc[t['open_date']])
        if isinstance(j0, (pd.Series, np.ndarray)): j0 = int(np.atleast_1d(j0)[0])
        side = 'short' if bool(t['is_short']) else 'long'
        tag = str(t['enter_tag'] or '')
        tr = sl.simulate_trade(pair, side, tag, j0-1, cols, n, entry_price=float(t['open_rate']))
        if tr is None:
            rows.append({'pair': pair, 'status': 'none'}); continue
        sim_net = ((tr.entry_price - tr.exit_price)/tr.entry_price if side=='short' else (tr.exit_price-tr.entry_price)/tr.entry_price) - 0.001
        rows.append({'pair': pair, 'status': 'ok', 'side': side,
                     'ft_reason': t['exit_reason'], 'sim_reason': tr.reason,
                     'ft_net': float(t['profit_ratio']), 'sim_net': float(sim_net),
                     'ft_close': t['close_date'], 'sim_close': pd.Timestamp(tr.exit_time),
                     'ft_rate': float(t['close_rate']), 'sim_rate': float(tr.exit_price),
                     'ft_dur': float(t['trade_duration'] or 0),
                     'sim_dur': (pd.Timestamp(tr.exit_time)-t['open_date']).total_seconds()/60.0})

r = pd.DataFrame(rows)
ok = r[r['status']=='ok'].copy()
print('simulated', len(ok), 'of', len(ft))
print('reason match %.1f%%' % (100*(ok['ft_reason']==ok['sim_reason']).mean()))
print('ft  mean %.4f median %.4f' % (ok['ft_net'].mean()*100, ok['ft_net'].median()*100))
print('sim mean %.4f median %.4f' % (ok['sim_net'].mean()*100, ok['sim_net'].median()*100))
print('mean abs diff %.4f pp' % ((ok['sim_net']-ok['ft_net']).abs().mean()*100))
print('corr %.3f' % ok['sim_net'].corr(ok['ft_net']))
print('close time exact match %.1f%%' % (100*(ok['ft_close']==ok['sim_close']).mean()))
print('dur diff median %.0f min' % (ok['sim_dur']-ok['ft_dur']).median())
print()
print(pd.crosstab(ok['ft_reason'], ok['sim_reason']).to_string())
print()
d = ok[(ok['sim_net']-ok['ft_net']).abs() > 0.01].sort_values('sim_net')
print('worst 12 divergences:')
print(d[['pair','side','ft_reason','sim_reason','ft_net','sim_net','ft_dur','sim_dur']].head(12).to_string())
ok.to_csv('/mnt/d/crypto-data/sigval/validate_okx_2025.csv', index=False)