#!/bin/bash
TOK=$(cat ~/.gh_token)
for u in "repos/davidzr/freqtrade-strategies" "users/davidzr" "users/davidzr/repos?per_page=100"; do
  echo "--- $u"; curl -s -w "\nHTTP:%{http_code}\n" -H "Authorization: Bearer $TOK" "https://api.github.com/$u" | tail -5
done