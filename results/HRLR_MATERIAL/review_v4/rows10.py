"""Section 10 read as a table: which combinations of named outcomes of T1..T5 meet no row, or two rows that say opposite things? Rows about VC are left out."""
import itertools as it, collections
T1=['pass','open','stop','und']; T3=['pass','map','stop:unnec/ready','stop:fail/second','ordinary','nov/und']; T4=['pass','label','idle','spare','nov/und']; T5a=['helps','stop','und']; T5b=['pass','stop','und']; REJ=[1,0]
c=collections.Counter(); ex={}
def rows(t1,t3,t4,a,b,r):
    s=[]
    if t3=='stop:unnec/ready': s.append('(a) supported as a way to store')
    if t3=='stop:fail/second': s.append('way of learning not supported')
    if t3=='map': s.append('map half supported')
    if t3=='pass' and t4 in('idle','spare','label'): s.append('(a) supported, (b) not')
    if t1==t3==t4==a==b=='pass' or (t1=='pass' and t3=='pass' and t4=='pass' and a=='helps' and b=='pass' and r): s.append('SUPPORTED')
    if t1=='stop' and t3.startswith('stop') and a=='stop': s.append('small form not supported')
    return s
for t1,t3,a in it.product(T1,T3,T5a):
    for t4,b,r in (it.product(T4,T5b,REJ) if t3=='pass' else [('-','-',0)]):
        s=rows(t1,t3,t4,a,b,r); k=(t3,t4 if t3=='pass' else '-',' + '.join(s) or 'NO ROW about T3/T4/T5b'); c[k]+=1
for k,n in sorted(c.items()): print(n,k)
