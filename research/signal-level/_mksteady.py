import json,os
sp="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2"
j=json.load(open(os.path.join(sp,"E0V1E64_V26_F40_FINAL.json")))
j["strategy_name"]="E0V1E64_V26_STEADY12"
json.dump(j,open(os.path.join(sp,"E0V1E64_V26_STEADY12.json"),"w"),indent=1)
cfg=json.load(open("/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-replica/config.json"))
cfg["strategy"]="E0V1E64_V26_STEADY12"
cfg["bot_name"]="E0V1E64_V26_STEADY12_LIVE"
cfg["dry_run_wallet"]=288.74
cfg["exchange"].pop("pair_whitelist",None)
cfg["pairlists"]=[{"method":"VolumePairList","number_assets":200,"sort_key":"quoteVolume",
  "refresh_period":3600,"lookback_timeframe":"1d","lookback_period":30,"min_value":100000}]
d="/mnt/c/Users/why/Desktop/ft_userdata/quant-research/data/private/live-steady"
os.makedirs(d,exist_ok=True)
json.dump(cfg,open(os.path.join(d,"config.json"),"w"),indent=1)
print("written")