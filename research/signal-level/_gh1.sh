#!/bin/bash
echo "== os =="; cat /etc/os-release | head -3
echo "== sudo =="; sudo -n true 2>&1 | head -2; echo "rc=$?"
echo "== apt gh =="; apt-cache policy gh 2>/dev/null | head -5
echo "== net github =="; curl -s -o /dev/null -w "github.com:%{http_code}\n" --max-time 15 https://github.com
curl -s -o /dev/null -w "objects:%{http_code}\n" --max-time 20 -I https://github.com/cli/cli/releases/latest
echo "== arch =="; uname -m