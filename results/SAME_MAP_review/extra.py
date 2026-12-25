"""Do a few more textbook equations lift N?  Raw answer of classify_ode, merged by the rule; equations written by the reviewer or taken from SymPy's docstrings."""
import sys; sys.path.insert(0,'.'); from ode_count_own import N,merged
from sympy import *; from sympy.solvers.ode import classify_ode
x=symbols('x'); a,b,c,d,k=symbols('a b c d k'); f=Function('f'); y=f(x); D=y.diff(x)
C={'lin coeff, docstring':(x+y+1)*D+(y-6*x+1),'lin coeff 1':D-(x+2*y+3)/(2*x+y+1),'lin coeff 2':D-(x-y+1)/(x+y-3),'lin coeff 3':D-((x+y+1)/(x+2))**2,'lin coeff 4':D-sin((x+y+1)/(x+2)),
'Bernoulli 1':D+x*y-x**2*y**3,'Bernoulli 2':D+y/x-x**2*y**2,'Bernoulli 3':D-y*sin(x)-cos(x)*y**4,'Bernoulli docstring-like':x*D+y-log(x)*y**2,
'almost linear 1':x**2*D/y**2-1/y*x+sin(x),'almost linear 2':cos(y)*D+x*sin(y)-x**2,'almost linear docstring':x*D+4*x*y+1,'almost 3':exp(y)*D+x*exp(y)-sin(x),
'Riccati s 1':a*D+b*y**2+c*y/x+d/x**2,'Riccati s 2':2*D+y**2-y/x+3/x**2,
'factorable 1':(D-y-x)*(D+y**2-x),'factorable 2':(D**2-x)*(D-exp(x*y)),
'var par 1':y.diff(x,2)+y-1/cos(x),'var par 2':y.diff(x,2)+4*y-tan(2*x),'undet':y.diff(x,2)+y-x*exp(x),
'eul var par 1':x**2*y.diff(x,2)-2*x*D+2*y-x**3*exp(x),'eul undet':x**2*y.diff(x,2)-4*x*D+6*y-x**3,'exact 1':(2*x*y+cos(x))+(x**2+exp(y))*D,'linear 1':D+x*y-exp(x)}
if __name__=='__main__':
    for n,e in C.items(): h=sorted({merged(z) for z in classify_ode(e,y)}-{None}); print(n,'|',e,'|',','.join(h),flush=True)
