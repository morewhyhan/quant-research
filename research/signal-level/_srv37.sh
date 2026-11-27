cp /tmp/_cfgpl.py /tmp/cfgpl.py
python3 /tmp/cfgpl.py
cd /root/ft_userdata && docker compose restart freqtrade 2>&1 | tail -2