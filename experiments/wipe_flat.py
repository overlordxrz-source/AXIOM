"""Program behind results/WIPE/flat_numbers.txt (first run inline, saved after review).  Exact chance (Irwin-Hall) and payback counts of research/designs/WIPE.md"""
from fractions import Fraction as F; from math import comb,factorial
def irwin(n,x):  # exact chance that the sum of n uniform numbers is below x
    x=F(x); return float(sum((-1)**k*comb(n,k)*(x-k)**n for k in range(int(x)+1))/factorial(n))
print('flat world, order-only system, mean of n problems below .7 of chance: n=40 %.6f  n=20 %.5f  n=10 %.4f'%tuple(irwin(n,F(35,100)*n) for n in (40,20,10)))
print('positive check: n=1 must be .35:',irwin(1,F(35,100)),'| n=2 by hand .7^2/2 =',.7**2/2,irwin(2,F(7,10)))
for L in (4,6,8,10,12):
    one=(8**L+1)/2; both=8**(L//2)*1.5; print('chain of %d parts: one-way %.4g steps, both ends %.4g, saving %.4g, problems until 1.38e9 steps of finding are paid back: %.3g'%(L,one,both,one-both,1.38e9/(one-both)))
