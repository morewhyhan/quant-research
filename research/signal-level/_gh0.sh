#!/bin/bash
echo "== gh =="; which gh && gh auth status 2>&1 | head -6
echo "== env =="; env | grep -i -E "github|gh_token" | sed "s/=.\{6\}.*/=<redacted>/" || echo none
echo "== git creds =="; ls -la ~/.git-credentials 2>/dev/null && sed "s#://[^@]*@#://<redacted>@#" ~/.git-credentials 2>/dev/null | head -3
echo "== gh hosts =="; sed "s/oauth_token: .*/oauth_token: <redacted>/" ~/.config/gh/hosts.yml 2>/dev/null || echo none
echo "== net =="; curl -s -o /dev/null -w "api:%{http_code} " --max-time 12 https://api.github.com/rate_limit; curl -s --max-time 12 https://api.github.com/rate_limit | head -20