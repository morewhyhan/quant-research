cp /tmp/Vol30dPairList.py /root/ft_userdata/user_data/Vol30dPairList.py
python3 /tmp/_cfgpl.py
cd /root/ft_userdata && docker compose restart freqtrade 2>&1 | tail -2