python3 - <<'PY'
import json
p='/root/ft_userdata/user_data/config.private.json'
d=json.load(open(p))
def prev(o,depth=0):
    if isinstance(o,dict):
        return {k: (prev(v,depth+1) if isinstance(v,(dict,list)) else v) for k,v in o.items()}
    if isinstance(o,list):
        return o[:3]+(["...%d"%len(o)] if len(o)>3 else [])
    return o
print(json.dumps(prev(d), indent=1)[:1500])
PY