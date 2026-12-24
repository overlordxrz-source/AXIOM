while pgrep -f "rivals.py 160 2 1" >/dev/null; do sleep 2; done
python3 tr.py tr1.txt outer left_501_3:left_509_3 mid_501_3:left_601_3 left_509_3:mid_501_3 mid_603_3:left_509_3 > tr.err 2>&1
python3 tr.py tr1.txt none left_509_3:left_601_3 >> tr.err 2>&1
python3 tr.py tr1.txt inner left_509_3:left_601_3 left_501_3:left_509_3 >> tr.err 2>&1
python3 tr.py tr1.txt outer2 left_501_3:left_509_3 >> tr.err 2>&1
python3 mk.py mid_509 mid_508 mid_510 mid_506 > mk.txt 2>&1
