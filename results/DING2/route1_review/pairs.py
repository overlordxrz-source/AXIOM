"""Reviewer: ordered arm bc (order bc, ab, both) against no order (both from the start): same start, same 15,000 updates, both join bc first.  Rule in predictions.txt (P11)."""
import re,sys,math,glob,statistics as st; sys.path.insert(0,'results/DING2/route1_review'); from recount import line; from analyse import rd
O='results/DING2/route1_review/'; e,_=rd(O+'same_moves.txt'); b={}; nets=''
for f in sorted(glob.glob(O+'short_moves_?.txt')): b.update(rd(f)[0])
for f in sorted(glob.glob(O+'short_nets_?.txt')): nets+=open(f).read()
ok=lambda t,s:(lambda m:m and float(m[1])>=.95 and max(float(m[2]),float(m[3]))>=.8 and float(m[4])<.2 and float(m[5])>=.5)(re.search(r"seed %d .*right (\S+) .*blocks 3:(\S+) 3':(\S+) .*move ab [\d.]+/(\S+) bc [\d.]+/(\S+) cd"%s,t))
same=open(O+'same.txt').read(); S=[s for s in range(31,41) if ('same',s,'dbc',22) in e and ('bc',s,'dbc',22) in b and ok(nets,s) and ok(same,s)]; print('pairs',S,'| bc arm not usable:',[s for s in range(31,41) if ('bc',s,'dbc',22) in b and not ok(nets,s)])
for s in S: print('seed',s,'| dbc ordered',[b['bc',s,'dbc',z]['.95'] for z in(21,22)],'no order',[e['same',s,'dbc',z]['.95'] for z in(21,22)],'| dab ordered',[b['bc',s,'dab',z]['.95'] for z in(21,22)],'no order',[e['same',s,'dab',z]['.95'] for z in(21,22)])
g=lambda d,a,s,k:st.mean(math.log(d[a,s,k,z]['.95']) for z in(21,22))
if len(S)>1:
    line('dbc: no order / ordered (P11)',[g(e,'same',s,'dbc')-g(b,'bc',s,'dbc') for s in S]); line('dab: no order / ordered',[g(e,'same',s,'dab')-g(b,'bc',s,'dab') for s in S])
    line('dab/dbc ordered',[g(b,'bc',s,'dab')-g(b,'bc',s,'dbc') for s in S]); line('dab/dbc no order',[g(e,'same',s,'dab')-g(e,'same',s,'dbc') for s in S])
