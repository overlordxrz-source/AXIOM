while kill -0 $1 2>/dev/null; do sleep 2; done
python3 t3.py planted:seq planted:tree planted:mid mid_601_3 left_601_3 mid_603_3 left_603_3 > t3_a.txt 2>&1
python3 t2.py mid_601_3 left_601_3 mid_603_3 left_603_3 > t2_a.txt 2>&1
python3 sw.py mid:601:3:left:15000 left:601:3:mid:15000 > sw_a.txt 2>&1
