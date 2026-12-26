cd /private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a; export VECLIB_MAXIMUM_THREADS=1
python3 real2.py heavy 0 19 s=.8; python3 real2.py heavy 1 19 s=.8; python3 real2.py yes 0 9 s=.6; python3 real2.py plain0 0 9; python3 real2.py twins 0 9; python3 real2.py twins 1 9
cd w/experiments/layer; python3 calib.py 0.45:1
