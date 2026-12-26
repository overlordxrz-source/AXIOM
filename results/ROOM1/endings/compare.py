"""the answer reader of ROOM1 against the second fresh checker's list of endings (problem, ending, fair human: r right, w wrong, n no single answer).   python3 -B compare.py"""
import json,os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','..','experiments','solver')); import room as R
C=json.load(open(os.path.join(H,'list_of_the_second_checker.json'))); I={x['n']:x for x in R.items()}; c={}
for n,t,m in C:
    v=R.number(t,I[n]['unit']); g='n' if v is None else 'r' if R.right(I[n],v) else 'w'; c[m+g]=c.get(m+g,0)+1
    if g!=m: print(n,repr(t),'| fair:',m,'| program:',g,v)
print(len(C),'endings; fair human first, program second:',dict(sorted(c.items())))
