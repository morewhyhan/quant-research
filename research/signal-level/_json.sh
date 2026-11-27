#!/bin/bash
echo "=== SERVER F40SCALED dir"; ssh root@162.211.183.120 'ls -la /root/ft_userdata/my-strategies/E0V1E64_V26_F40SCALED_LIVE/ | grep -i json'
echo "=== LOCAL live-replica dir"; ls -la /mnt/c/Users/why/Desktop/ft_userdata/quant-research/strategies/e0v1e/v26-2x2/live-replica/ | grep -i json
