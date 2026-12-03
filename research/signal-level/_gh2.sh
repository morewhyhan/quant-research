#!/bin/bash
cd /tmp
curl -sL --max-time 90 -o gh.tgz https://github.com/cli/cli/releases/download/v2.45.0/gh_2.45.0_linux_amd64.tar.gz
ls -l gh.tgz; file gh.tgz 2>/dev/null | head -2
tar tzf gh.tgz 2>/dev/null | head -3