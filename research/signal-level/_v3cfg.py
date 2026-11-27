import json,os
base='/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/'
for f in ['cfg_2025_prior.json','cfg_2026_pool.json']:
    c=json.load(open(base+f))
    print(f, len(c['exchange']['pair_whitelist']), 'stake',c.get('stake_amount'),'wallet',c.get('dry_run_wallet'),'mot',c.get('max_open_trades'),'fee',c.get('fee'))
d='/mnt/c/Users/why/Desktop/ft_userdata/user_data/data/'
for x in ['okx_2025_full_server_archive','okx_2026_pool']:
    p=d+x+'/futures'
    print(x, len(os.listdir(p)) if os.path.isdir(p) else 'MISSING')
