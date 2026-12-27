# own law cells. e=1: every operation always throws a second part
for s in 9 13 19 27 40 61; do ./bigR 8 4 $s 1 30 78 8000000 0 0 skip; done
for s in 9 13 19 27 40 61; do ./bigR 8 4 $s 1 30 78 8000000 0 1 skip; done
for s in 9 13 19 27; do ./bigR 8 4 $s 1 12 78 6000000 0 0; done
for s in 31 61 121 241; do ./bigR 3 1 $s 0 200 78 2000000 0 0; done
for s in 31 61 121 241; do ./bigR 6 1 $s 0.5 40 78 8000000 0 0 skip; done
for s in 13 21 31 45; do ./bigR 6 2 $s 0.95 40 78 8000000 0 0 skip; done
for s in 9 13 19 27; do ./bigR 8 2 $s 1 30 78 8000000 0 0 skip; done
