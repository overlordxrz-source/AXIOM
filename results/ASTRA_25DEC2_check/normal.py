"""The pairs near the bound once more with the columns of both tables brought to geometric mean 1, as carry_map.py does with every table and as Astra's pair has it.  Only negligible entries are changed.  python3 normal.py"""
import sys,math; from fractions import Fraction as F
sys.argv=['big.py']; exec(open('results/ASTRA_25DEC2_check/big.py').read().split("if __name__=='__main__':\n    for W")[0])
def even(T,t):   # negligible entries (at most 1.01 t) get, column by column, one common size that makes all three column products equal to q; then one factor for the whole table
    small=[[i for i in range(3) if T[i][c]<=F(101,100)*t] for c in range(3)]; big=[math.prod(float(T[i][c]) for i in range(3) if i not in small[c]) for c in range(3)]
    q=min(b*float(t)**len(s) for b,s in zip(big,small)); U=[list(r) for r in T]
    for c in range(3):
        for i in small[c]: U[i][c]=F((q/big[c])**(1/len(small[c])))
    f=F(q**(-1/3)); return [[x*f for x in r] for r in U]
for W in(8,12,16):
    A,B=corner(W,.004); t=R(math.exp(-W)*1e-4); A,B=even(A,t),even(B,t)
    print('column products, logarithms:',['%.1e'%abs(sum(math.log(r[c]) for r in T)) for T in(A,B) for c in range(3)])
    say('W = %d, columns of both tables with geometric mean 1\n  target %s\n  donor  %s'%(W,show(A),show(B)),A,B,(W,))
