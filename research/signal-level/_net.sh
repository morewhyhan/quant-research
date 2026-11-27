#!/bin/bash
echo "== direct"
timeout 20 curl -s -o /dev/null -w "%{http_code}\n" "https://www.okx.com/api/v5/public/time"
echo "== proxy"
timeout 20 curl -s -x http://127.0.0.1:10810 -o /dev/null -w "%{http_code}\n" "https://www.okx.com/api/v5/public/time"
echo "== binance proxy"
timeout 20 curl -s -x http://127.0.0.1:10810 -o /dev/null -w "%{http_code}\n" "https://fapi.binance.com/fapi/v1/time"
