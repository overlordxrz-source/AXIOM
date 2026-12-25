"""Point 4, exact.  Mean number of yes/no guesses (or steps); a finder is an order of candidates unless said otherwise.   python3 decoy.py"""
from fractions import Fraction as Q; from itertools import permutations as P,product
def cost(o,w): return sum(p*(o.index(c)+1) for c,p in w.items())          # w: chance of each candidate being right in that world
def mixed(os,w): return sum(cost(o,w) for o in os)*Q(1,len(os))
def table(name,worlds,kept,fresh,flat):
    k=len(worlds); m=sum(mixed(kept[i],worlds[i]) for i in range(k))/k; x=sum(mixed(kept[i],worlds[j]) for i in range(k) for j in range(k) if i!=j)/(k*(k-1)); f=sum(mixed(fresh,w) for w in worlds)/k
    F=sum(mixed(kept[i],flat) for i in range(k))/k; print('%-44s matched %s | swapped %s | fresh %s | matching gains %s | swapped against fresh gains %s | flat world: kept %s, fresh %s'%(name,m,x,f,x-m,f-x,F,mixed(fresh,flat)))
u=lambda s:{c:Q(1,len(s)) for c in s}
table("Astra's decoy (A right / B right)",[{'A':Q(1)},{'B':Q(1)}],[['AB'],['BA']],['AB','BA'],u('AB'))
table('order good in every world (C never right)',[u('AB'),u('AB')],[['ABC','BAC']]*2,[''.join(p) for p in P('ABC')],u('ABC'))
table('both at once',[{'A':Q(1)},{'B':Q(1)}],[['ABC'],['BAC']],[''.join(p) for p in P('ABC')],u('ABC'))
# a real method that fits one kind of problem only: 64 candidates; world 1: halves can be compared (8+8 steps), world 2: "is it among these?" may be asked (6 steps); a method in the wrong world finds nothing and falls back to plain trying
pl=Q(65,2); a,b=16,6; print('two real methods, each for one kind of world       matched %s | swapped %s | fresh %s -> matching gains although no order is stored'%(Q(a+b,2),(a+pl+b+pl)/2,pl))
# with yes/no checks of whole candidates nothing but the order is left: list every deterministic finder over 3 candidates that never repeats a guess
S=set()
def go(done):
    if len(done)==3: S.add(done); return
    for c in 'ABC':
        if c not in done: go(done+c)
go(''); print('different finders over 3 candidates with yes/no replies:',len(S),'= orders:',len(list(P('ABC'))),'-> "same logic, other order" is another finder; nothing is left to cross')
# decoy crossed: guess order fixed from outside
print('decoy with the order fixed from outside: both finders cost',[str(cost('AB',w)) for w in ({'A':Q(1)},{'B':Q(1)})],'-> gain 0, so where order can be set from outside the cross names the decoy rightly')
# "arbitrarily large": against a newcomer that may remember its own first find
for n in (1,10,1000): fix=Q(3,2)*n; mem=Q(3,2)+(n-1); print('problems',n,'| kept',n,'| fixed random order',fix,'saves',fix-n,'| newcomer that remembers its find',mem,'saves',mem-n)
