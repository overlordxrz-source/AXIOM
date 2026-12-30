#!/bin/bash
# heavy.sh LOCKNAME COMMAND...: machine rule "at most 2 heavy jobs at once", whoever started them. Waits until fewer than two programs use more than 70% of a core (system and games not counted), then runs the command.
# A lock folder makes sure two of my own waiting jobs do not start in the same moment.
L=~/Projects/AXIOM/scratch/heavy.lock; n(){ ps -Ao pcpu,comm | awk '$1>70' | grep -Evc 'WindowServer|Roblox|Claude|Virtualization|kernel_task|mds|Google|Safari|backupd|photoanalysisd|claude$'; }
while :; do if mkdir "$L" 2>/dev/null; then if [ "$(n)" -lt 2 ]; then "${@:2}" & p=$!; sleep 6; rmdir "$L"; wait $p; exit $?; fi; rmdir "$L"; fi; sleep 3; done
