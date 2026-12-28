"""From the repository root, recompute decisions from the committed data, without writing evidence."""
import subprocess
import sys
from pathlib import Path

cases={
    'match':'BRIDGE29/match',
    'ding':'BRIDGE29/ding',
    'free':'BRIDGE29/free',
    'transfer':'FARORDER/transfer',
    'bill':'LINKBILL/bill',
    'cycle':'PAIRPLAN/cycle',
    'follow':'FOLLOWLINK/follow',
    'popular':'POPULAR29/retry',
    'online':'PAIRLEARN/online',
}
for program,name in cases.items():
    expected=Path('results',name+'.log').read_bytes()
    args=[sys.executable,'-B']
    if program=='match':
        args+=['-c',"""import experiments.bridge29.match as m
out=m.evaluate()
assert m.json.loads(m.json.dumps(out,default=lambda a:a.tolist()))==m.json.loads(m.Path('results/BRIDGE29/matches.json').read_text())"""]
    else:
        args+=['experiments/bridge29/'+program+'.py']
    r=subprocess.run(args,capture_output=True,timeout=60)
    if r.returncode or r.stderr or r.stdout!=expected or not expected:
        print(program,'exit',r.returncode,repr(r.stderr[:1000]),'same log',r.stdout==expected)
        raise SystemExit(1)
    print(program,len(expected),'bytes identical')
