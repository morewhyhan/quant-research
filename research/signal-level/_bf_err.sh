#!/bin/bash
for m in 202307 202309 202608 202610; do echo "== $m =="; grep -E "ERROR|Error|error" /tmp/bf_$m.log | tail -4; done