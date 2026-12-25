"""ROUTE1, the parts without a rule: forecasts 221 to 223, untrained start, needed product after step 1.  Written while the run was going, before any transfer result was read.  python3 experiments/ding2/route1_extra.py MOVES FRESH [STEP]"""
import sys,re,math,statistics as st
step=float(sys.argv[3]) if len(sys.argv)>3 else .003; t={}; f={}; need={}
for p in sys.argv[1:3]:
    for l in open(p):
        m=re.match(r'(?:r_(\w+)_|fresh:)(\d+) \| task (\w+) \| step ([\d.e-]+) \| .95 after (\w+) .*needed product after step 1 (\S+)',l); k=3010 if m[5]=='None' else int(m[5])
        if float(m[4])==step or not m[1]: (t if m[1] else f)[(m[1],int(m[2]),m[3]) if m[1] else (int(m[2]),m[3])]=k; need[m[1] or 'fresh',int(m[2]),m[3]]=float(m[6])
S=sorted({k[1] for k in t}); print('seeds',S)
print('#221 arm bc: dbc faster than dab in',sum(t['bc',s,'dbc']<t['bc',s,'dab'] for s in S),'of',len(S)); print('#222 arm ab: dab faster than dbc in',sum(t['ab',s,'dab']<t['ab',s,'dbc'] for s in S),'of',len(S))
for a,k,w in (('ab','dbc','does not fit'),('bc','dab','does not fit'),('ab','dab','fits'),('bc','dbc','fits'),('ab','dac','neutral'),('bc','dac','neutral')):
    r=[t[a,s,k]/f[s,k] for s in S]; print('arm %s task %s (%s): time / untrained start, median %.2f, slower than untrained in %d of %d | %s'%(a,k,w,st.median(r),sum(x>1 for x in r),len(S),' '.join('%.2f'%x for x in r)))
for a,k in (('ab','dab'),('ab','dbc'),('bc','dab'),('bc','dbc'),('fresh','dab'),('fresh','dbc')): print('needed product stands after step 1 of the new solution:',a,k,' '.join('%.2f'%need[a,s,k] for s in S))
print('untrained start:',{k:[f[s,k] for s in S] for k in('dab','dbc','dac')})
