"""After the review of CARRY1 (26 December, 20:25): does the best first query really stay put at five values, and which entries were grid effects?
usage: python3 carry_check.py CASE"""
import sys; from carry import *
g=lambda m,*x:sorted(set([F(i,m) for i in range(m+1)]+list(x)))
def show(name,old,new):
    st=new.start(); q=[new.Q(st,new.K,i) for i in range(new.n)]; b=min(q)
    print(name,'| old best first',old.openings(),'| new best first',[i+1 for i,x in enumerate(q) if x==b],'| best',f(b),'| each first query over the best:',[f(x/b) if b else 'loss '+f(x) for x in q],flush=True)
c=sys.argv[1]; I=lambda n:insertion(half(n))
if c=='avg51':
    for m in (8,12): G=g(m); show(f'average, n=5 K=1, {m+1} values',Game(5,1,G,I(5)),Game(5,1,G,avg_leaf(5,G,half(5)),avg=True))
if c=='avg53': G=g(6); show('average, n=5 K=3, 7 values',Game(5,3,G,I(5)),Game(5,3,G,avg_leaf(5,G,half(5)),avg=True))
if c=='tau53':
    for t in (F(7,16),F(1,4)): G=g(16); show(f'threshold {t} known, n=5 K=3, 17 values',Game(5,3,G,I(5)),Game(5,3,G,insertion(half(5),t)))
if c=='w54':
    G=g(12); third=[F(1,4)/3**i for i in range(5)]; o=Game(5,4,G,I(5)); show('weights 1/2, n=5 K=4, 13 values',o,o); show('weights 1/3, n=5 K=4, 13 values',o,Game(5,4,G,insertion(third)))
if c=='w53': G=g(16); third=[F(1,4)/3**i for i in range(5)]; show('weights 1/3, n=5 K=3, 17 values',Game(5,3,G,I(5)),Game(5,3,G,insertion(third)))
if c=='b43': G=g(45,F(1,20)); show('one more query, n=4 K=2 to 3, 46 values with 1/9',Game(4,2,G,I(4)),Game(4,3,G,I(4)))
