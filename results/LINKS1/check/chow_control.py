"""Control for chow.py: the same count over ALL monotone rules for 4 voters, weighted or not. Here different rules must share their counts, else the check could not fail."""
import collections
n=4; F=[f for f in range(1<<16) if all(not f>>m&1 or f>>(m|1<<i)&1 for m in range(16) for i in range(n))]
cnt=lambda f:tuple(sum(1 for m in range(16) if f>>m&1 and m>>i&1) for i in range(n)); D=collections.defaultdict(list)
for f in F: D[cnt(f)].append(f)
print('4 voters:',len(F),'monotone rules, the two constant ones included; different rules with the same count per voter:',sum(len(v) for v in D.values() if len(v)>1),'rules in',sum(len(v)>1 for v in D.values()),'groups')
# which rules are weighted: small whole-number weights 0..6, every order of the voters
W={0,(1<<16)-1}
import itertools
for w in itertools.product(range(7),repeat=n):
    s=[sum(w[i] for i in range(n) if m>>i&1) for m in range(16)]
    for q in range(1,sum(w)+1): W.add(sum(1<<m for m in range(16) if s[m]>=q))
print('of these weighted:',len(W),'; weighted rules that share their count with any other monotone rule:',sum(len(D[cnt(f)])>1 for f in W))
