#!/bin/bash
date
free -g | head -2
ps -eo etimes,rss,cmd | grep 'freqtrade backtesting' | grep -v grep | cut -c1-90
