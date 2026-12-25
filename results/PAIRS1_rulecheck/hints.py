"""What is a kept hint worth?  Expected number of pairs tried, exact: blind order against 'pairs that touch / lie inside the kept companions first'. One valid pair per loop."""
import math
C=167; M=C*(C-1)//2; blind=(M+1)/2; c=lambda n,k:math.log2(math.comb(n,k))
print('blind %.1f tries of %d pairs'%(blind,M))
for n,inside in((1,None),(8,1),(15,1),(21,1),(40,1),(50,1)):
    if inside is None: t=(C-1+1)/2; print('hub kept (one name, %.1f bits): %.1f tries, %.0f times fewer, on every loop that uses it'%(c(C,1),t,blind/t))
    else: m=n*(n-1)//2; t=(m+1)/2; print('%2d companions kept that contain a pair for the loop (%.0f bits): %.1f tries, %.0f times fewer'%(n,c(C,n),t,blind/t))
for T in(1,5,10,19,20,40): m=T*(C-1)-T*(T-1)//2; print('%2d anchors kept (%.0f bits), pairs touching one of them first: %d pairs, %.1f times fewer'%(T,c(C,T),m,blind/((m+1)/2)))
print('hub given to every arm: %d partners left, a random one fits with chance %.4f (old limit .05)'%(C-1,1/(C-1)))
