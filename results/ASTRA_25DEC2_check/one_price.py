"""The W = 8 pair near the bound, exact fractions at one simple price strictly inside the range.  python3 one_price.py"""
import sys,math; from fractions import Fraction as F
sys.argv=['big.py']; src=open('results/ASTRA_25DEC2_check/big.py').read().split("if __name__=='__main__':\n    for W")[0]; exec(src)
A,B=corner(8,.004)
for p in((F(2950),F(1),F('1.01')),(F(2900),F(1),F('1.025'))):
    l=[math.log(x) for x in p]; t=[(x-sum(l)/3)/8+1/3 for x in l]; a=[M.dot(r,p) for r in A]; b=[M.dot(r,p) for r in B]; i=b.index(min(b)); s=sorted(b)
    print('prices',[float(x) for x in p],'place in the grid triangle (t, all above 0)',['%.5f'%x for x in t],'| donor picks method',i,'lead %.1e'%float(s[1]/s[0]-1),'| target costs',['%.6g'%float(x) for x in a],'| borrowed method costs %.4g times the cheapest'%float(a[i]/min(a)))
A,B=strip(8,0); p=(F(54),F('1.2'),F(1)); a=[M.dot(r,p) for r in A]; b=[M.dot(r,p) for r in B]; i=b.index(min(b)); print('strip pair, prices 54 : 1.2 : 1 (inside the hexagon), donor picks',i,'| borrowed method costs %.4g times the cheapest'%float(a[i]/min(a)))
