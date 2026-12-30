"""Does BALANCE depend on which descriptions were listed, and on choosing the influence afresh?"""
import sys; sys.path.insert(0,'results/SWITCH1/review')
from own import *
def add(D,v): D=dict(D); D['X']=np.column_stack([D['X'],v]); return D
T,E=get(A,'sort'),get(B,'sort'); g=lambda D:D['X'][:,0]*np.log2(D['X'][:,0])/(2*D['X'][:,0]+D['X'][:,4])
show('sort, n fixed',T,E,fix=0); show('sort + n log n/(2n+span)',add(T,g(T)),add(E,g(E))); show('  same, 32 slices',add(T,g(T)),add(E,g(E)),bins=32)
T,E=get(A,'common part'),get(B,'common part'); show('common, small fixed',T,E,fix=0); r=lambda D:D['X'][:,1]/D['X'][:,0]; show('common + big/small',add(T,r(T)),add(E,r(E))); show('  same, 32 slices',add(T,r(T)),add(E,r(E)),bins=32)
T,E=get(A,'find text'),get(B,'find text'); show('find text, first fixed',T,E,fix=2); show('find text, m fixed',T,E,fix=0)
