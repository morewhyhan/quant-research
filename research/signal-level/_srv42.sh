docker exec freqtrade python3 -c "
import subprocess
print(subprocess.run(['grep','-rln','PercentChangePairList','/freqtrade/freqtrade/','/usr/local/lib/python3.14/site-packages/'],capture_output=True,text=True).stdout[:1500])
"