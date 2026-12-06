#!/bin/bash
set -u
cd /mnt/c/Users/why/Desktop/ft_userdata/quant-research
rm -rf research/github-quant-graph research/github-quant-graph-official research/github-strategy-queue
rm -f research/signal-level/_gh*.py research/signal-level/_gh*.sh
rm -f research/signal-level/_og*.py research/signal-level/_og*.sh
rm -f research/signal-level/_sa*.py research/signal-level/_sa*.sh
rm -rf research/signal-level/__pycache__
rm -rf "$HOME/gh-strategies" "$HOME/qsc" "$HOME/qsc2" /mnt/d/gh-strategies
echo "removed"
du -sh . 2>/dev/null
