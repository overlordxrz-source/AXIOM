cd /private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a; export VECLIB_MAXIMUM_THREADS=1
for s in 0 1 2; do python3 real.py entry $s 19 s=1; done
python3 real.py yes 0 19 s=.6; python3 real.py yes 1 19 s=.6
for sc in split group groupsplit; do for w in plain0 twins; do python3 strip.py $w 100 19 $sc; done; done
