cd /private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a; export VECLIB_MAXIMUM_THREADS=1
for a in "twins 60 19 group" "twins 60 19 atomsgroup" "plain0 60 19 atomsgroup" "plain0 60 19 atoms" "twins 60 19 atoms"; do python3 strip2.py ${=a}; done
