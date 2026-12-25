"""Reviewer, part 2: toy checks of the counterexamples to 'finitely many routes, so a cheapest exists and N is a whole number'.
All kinds of step are finitely many and cost at least 1 in (a), (b) and (d). Exact fractions. usage: python3 -B part2_checks.py"""
from fractions import Fraction as F
import itertools
# (a) Tries A and B, both cost 1, both succeed with chance 1/2. Bill = expected cost. Every infinite plan of A/B costs 2: truncated plans show it.
def plan_cost(p):   # cost of following p, then going on for ever (rest costs 2 by the same sum)
    c=F(0); alive=F(1)
    for _ in p: c+=alive; alive/=2
    return c+alive*2
for n in(1,3,6): print('(a) different plans for the first %d tries: %d, all with expected cost'%(n,2**n),{str(plan_cost(p)) for p in itertools.product('AB',repeat=n)})
# (b) coin 1, guess 1 (right with 1/2), solve 100 (right). Valid: right with chance MORE than 2/3. Least expected cost with at most n coins in a row.
def pareto(P):
    best=[]
    for s,c in sorted(P,key=lambda z:(-z[0],z[1])):
        if not best or c<best[-1][1]: best.append((s,c))
    return best
S=pareto([(F(0),F(0)),(F(1,2),F(1)),(F(1),F(100))]); leaf=S
for n in range(0,8):
    if n: S=pareto(leaf+[((a+b)/2,1+(x+y)/2) for a,x in S for b,y in S])
    m=min(c for s,c in S if s>F(2,3)); m2=min([c for s,c in S if s>=F(2,3)]); print('(b) at most %d coins: cheapest valid route costs %s = %.5f; limit 36, never reached (needs exactly 2/3)'%(n,m,float(m)))
# (c) one KIND of step with a free number k: "press button k", cost 1 + 1/k, any button is right.  No cheapest; with cost 1 for all k: infinitely many cheapest.
print('(c) cost of pressing button k = 1, 10, 100, 1000:',[float(1+F(1,k)) for k in(1,10,100,1000)],'-> no smallest')
# (d) total bill = largest single step (like peak memory), not the sum: every longer route with idle steps ties.
print('(d) bill = largest step: routes "go" + n idle steps cost',{max([1]+[1]*n) for n in range(6)},'for every n -> infinitely many cheapest')
# control: under the full conditions (sum of costs, no chance, fixed steps) counting gives a finite number. Reach 7 from 1 with +1 (1) and *2 (1).
def ways(t,steps):
    L=[(1,0,'')]; 
    while True:
        hit=[p for v,c,p in L if v==t]
        if hit: return L[0][1],hit
        L=[(f(v),c+1,p+n) for v,c,p in L for n,f in steps]
print('(control) 1 to 7 with +1 and *2: least cost and all cheapest routes',ways(7,[('+',lambda v:v+1),('*',lambda v:v*2)]),'| with a second name d for *2:',ways(7,[('+',lambda v:v+1),('*',lambda v:v*2),('d',lambda v:v*2)]))
