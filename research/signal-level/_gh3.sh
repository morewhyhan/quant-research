#!/bin/bash
TOK=$(cat ~/.gh_token)
echo "== quota =="; curl -s -H "Authorization: Bearer $TOK" https://api.github.com/rate_limit | head -12
echo "== repo =="; curl -s -H "Authorization: Bearer $TOK" https://api.github.com/repos/davidzr/freqtrade-strategies | python3 -c "import sys,json; d=json.load(sys.stdin); print({k:d.get(k) for k in [\"full_name\",\"stargazers_count\",\"forks_count\",\"subscribers_count\",\"watchers_count\",\"description\",\"language\",\"created_at\",\"pushed_at\",\"open_issues_count\"]})"