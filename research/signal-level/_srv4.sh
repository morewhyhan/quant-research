A=/root/ft_userdata/my-strategies/_archive_20261127_205448/E0V1E64_V26_F40SCALED_LIVE
ls $A
echo "=== research_common.py (server) ==="
cat $A/research_common.py
echo "=== E0V1E_v3.py head grep ==="
grep -n "not approved\|approved\|RESEARCH" $A/E0V1E_v3.py | head
