python3 -c "import json;c=json.load(open('/root/ft_userdata/user_data/config.json'));print(json.dumps(c.get('api_server'),indent=1)[:400])"
echo "=== try creds ==="
for pw in 123 freqtrade; do
  code=$(curl -s -o /tmp/w.json -w '%{http_code}' -u freqtrade:$pw http://127.0.0.1:8080/api/v1/whitelist)
  echo "pw=$pw code=$code size=$(wc -c </tmp/w.json)"
  head -c 200 /tmp/w.json; echo
done