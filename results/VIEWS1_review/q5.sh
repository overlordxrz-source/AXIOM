while pgrep -f "sh q3.sh" >/dev/null || pgrep -x bigR >/dev/null; do sleep 1; done
for gl in 0 1; do for s in 31 61 121; do ./bigR 4 3 $s 0.9 150 91 8000000 $gl 0; done; done > goal.txt 2>&1
