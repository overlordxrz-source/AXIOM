cd /private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a; export VECLIB_MAXIMUM_THREADS=1
python3 strip2.py fields 12 9 asis; python3 strip2.py fields 12 9 asis 64 .1; python3 strip2.py fields 12 9 asis 64 .4 fs=8; python3 strip2.py fieldtwins 12 9 asis; python3 strip2.py fieldtwins 12 9 asis 64 .1 fs=8
python3 e2e.py
for w in "entry 12 19 asis 256 .4 s=1" "yes 12 19 asis 256 .4 s=.6"; do python3 strip2.py ${=w}; MASK=entry python3 strip2.py ${=w}; OTHER=1 python3 strip2.py ${=w}; done
