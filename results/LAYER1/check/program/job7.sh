cd /private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a; export VECLIB_MAXIMUM_THREADS=1
FAKE=block python3 strip2.py iso 60 19 asis 64 .8 s=3 fs=15
FAKE=all python3 strip2.py iso 60 19 asis 64 .8 s=3 fs=15
for w in fields fieldtwins; do for s in 1 2 3 4 5 6 7 8 9 10 11 12; do python3 real.py $w $s 19 fs=8 | grep -E "=====|shuffled laws:|  trained  |  untrained  |V1 the"; done; done
