while pgrep -f "rivals.py 80 4 1" >/dev/null; do sleep 2; done
python3 trained.py author 12 1 > t_author.txt 2>&1; python3 trained.py different 20 2 > t_diff.txt 2>&1; python3 trained.py same 20 3 > t_same.txt 2>&1
