cd /private/tmp/claude-501/s/723110316957/scratchpad/layer_check_b
while pgrep -f "e[345].py" >/dev/null; do sleep 1; done
python3 -B e6.py > e6.txt 2>&1; python3 -B e7.py > e7.txt 2>&1; echo finished
