"""Pairs of cost tables that agree at all 231 prices, each method winning somewhere on the grid, and yet lose a lot at a price inside the same range.  python3 big.py"""
import sys,math; sys.path.insert(0,'results/ASTRA_25DEC2_check'); sys.argv=['maps.py','none']
import maps as M; from fractions import Fraction as F
exec(open('results/ASTRA_25DEC2_check/range.py').read().split("if __name__=='__main__':")[0].replace("sys.argv=['maps.py','none']",'pass'))
R=lambda x,d=6:F(('%.'+str(d)+'e')%x)    # numbers of 7 digits, so that the tables can be written down
def corner(W,s):
    """near the bound: method 0 wins only at the corner price (1, e^W, 1) of the grid; in the donor its region reaches round, outside the range, to a price just beside the corner (e^W, 1, 1)"""
    e=math.exp; l1,l2,k=e(-(1-2*s)*W),e(-.98*W),1.; m1=e(-(1-s/2)*W); t=e(-W)*1e-4; h=.003
    j=lambda b:(b[0]+l1,b[1]+l2,b[2]-k); q=lambda b:(b[0]-m1,b[1],b[2]+1.)
    b=(m1+t,t,k+t); don=[b,j(b),q(b)]; J=(h*(l1+m1)+t,1.,t); K=(J[0]-h*(l1+m1),J[1]-h*l2,J[2]+2*h); return [[R(x) for x in r] for r in([.99*e(W),t,t],J,K)],[[R(x) for x in r] for r in don]
def strip(W,low):
    """method 2 wins only where ln p2 = ln p3 in rows 0, 2, .. low of the grid (row a: p1 = e^(Wa/20)); in the donor a narrow strip between two lines of prices runs from there up to the corner (e^W, 1, 1)"""
    e=math.exp; c=e(-W/40); y=e(W/20); t=e(-2*W)*1e-2; r=lambda a:e(W*(1.5*a/20-.5)); mid=r(low+1)      # r: price 1 / price 3 at the middle of row a
    slack=1-2*c/(1+1/c**2)*1.0; u=(1-c)/(y-1); top=1-(u/c+c-u)                                          # lead of method 2 in the middle of the strip when price 1 does not count
    g=.5*top*e(-.975*W); d=g*mid; u=(1-c+d)/(y-1); don=[(t,t,1.),(t,c,t),(g+t,u,c-u-d)]
    if low==0: tar=[(t,t,1.),(t,c,t),(e(.4625*W),t,t)]
    else: D=.95*(c-u)/(1/(y-1)+1/(1-1/y)); U=(1-c+D)/(y-1)*1.0001; tar=[(t,t,1.),(t,c,t),(D/mid,U,c-U-D)]
    return [[R(x,14) for x in q] for q in tar],[[R(x,14) for x in q] for q in don]
show=lambda T:'  '.join('('+', '.join('%.7g'%float(x) for x in r)+')' for r in T)
if __name__=='__main__':
    for W in(8,12,16):
        A,B=corner(W,.004); say('near the bound, W = %d\n  target %s\n  donor  %s'%(W,show(A),show(B)),A,B,(W,))
    for W in(8,12,16):
        for low in(0,4,8):
            A,B=strip(W,low); say('strip, W = %d, middle prices of rows 0 to %d (every second)\n  target %s\n  donor  %s'%(W,low,show(A),show(B)),A,B,(W,))
