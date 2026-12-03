#!/bin/bash
echo "== 剩余容器 =="; docker ps --format '{{.Names}}|{{.Status}}'
echo "== 磁盘 =="; df -h / | tail -1
echo "== 内存 =="; free -m | head -2
echo "== freqtrade =="; docker ps --filter name=freqtrade --format '{{.Status}}'