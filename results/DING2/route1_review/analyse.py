"""Reviewer: I for every threshold and data seed, both splits, replay check, probes.  python3 analyse.py main FILE | same NETFILE MOVEFILE"""
import sys,re,math,statistics as st; sys.path.insert(0,'results/DING2/route1_review'); from recount import p1,line,read
def rd(p):
    d={};P={}
    for l in open(p):
        m=re.match(r'(\S+) \| task (\w+) \| step (\S+) \| dataseed (\d+) \| at .5 .8 .9 .95: (\w+) (\w+) (\w+) (\w+)',l); _,a,s=m[1].split('_'); k=(a.replace('w',''),int(s),m[2],int(m[4])); d[k]=dict(zip(('.5','.8','.9','.95'),(3010 if x=='None' else int(x) for x in m.groups()[4:8])))
        P[k]={int(i):[float(v) for v in vs] for i,*vs in re.findall(r'step (\d) left (\S+) right (\S+) ab (\S+) bc (\S+)',l)}
    return d,P
if __name__=='__main__':
    if sys.argv[1]=='main':
        d,P=rd(sys.argv[2]); S=sorted({k[1] for k in d}); D=sorted({k[3] for k in d}); K=sorted({k[2] for k in d}); f,g=('dab','dbc') if 'dab' in K else ('abd','bcd')
        if 'dab' in K:
            m=read('results/DING2/route1/moves.txt'); c=[(d[a,s,k,21]['.95'],d[a,s,k,21]['.5'])==m[a,s,k,.003][:2] for a in('ab','bc') for s in S for k in(f,g) if (a,s,k,21) in d]; print('replay with data seed 21: identical',sum(c),'of',len(c))
        L=lambda a,s,k,z,th:math.log(d[a,s,k,z][th]); I=lambda s,z,th:L('ab',s,g,z,th)-L('ab',s,f,z,th)+L('bc',s,f,z,th)-L('bc',s,g,z,th)
        for z in D:
            for th in('.5','.8','.9','.95'): line(f'data seed {z} threshold {th} I',[I(s,z,th) for s in S])
            th='.95'; line(f'  arm ab alone: {g}/{f}',[L('ab',s,g,z,th)-L('ab',s,f,z,th) for s in S]); line(f'  arm bc alone: {f}/{g}',[L('bc',s,f,z,th)-L('bc',s,g,z,th) for s in S]); line(f'  {f}: arm bc/arm ab',[L('bc',s,f,z,th)-L('ab',s,f,z,th) for s in S]); line(f'  {g}: arm ab/arm bc',[L('ab',s,g,z,th)-L('bc',s,g,z,th) for s in S])
            print('  median updates',{(a,k):st.median(d[a,s,k,z]['.95'] for s in S) for a in('ab','bc') for k in K})
        if len(D)>1:
            print('\nmean over data seeds',D); th='.95'; av=lambda F:[st.mean(F(s,z) for z in D) for s in S]
            line('I',av(lambda s,z:I(s,z,th))); line(f'  arm ab alone: {g}/{f}',av(lambda s,z:L('ab',s,g,z,th)-L('ab',s,f,z,th))); line(f'  arm bc alone: {f}/{g}',av(lambda s,z:L('bc',s,f,z,th)-L('bc',s,g,z,th))); line(f'  {f}: arm bc/arm ab',av(lambda s,z:L('bc',s,f,z,th)-L('ab',s,f,z,th))); line(f'  {g}: arm ab/arm bc',av(lambda s,z:L('ab',s,g,z,th)-L('bc',s,g,z,th)))
            if len(D)==2: x,y=[[I(s,z,th) for s in S] for z in D]; print('I per pair, data seed',D[0],'against',D[1],': correlation %.2f'%st.correlation(x,y))
        if 'dab' in K:
            print('\nprobes (share right after averaging): which pair of the NEW word is joined; left = first two, right = last two')
            for a in('ab','bc'):
                for k in(f,g):
                    for z in D: print(a,k,'data',z,'| step 1 left',' '.join('%.2f'%P[a,s,k,z][1][0] for s in S),'right',' '.join('%.2f'%P[a,s,k,z][1][1] for s in S),'| step 2 left',' '.join('%.2f'%P[a,s,k,z][2][0] for s in S),'right',' '.join('%.2f'%P[a,s,k,z][2][1] for s in S))
    else:
        d,P=rd(sys.argv[3]); G={'ab':[],'bc':[]}; ds=sorted({k[3] for k in d})
        for l in open(sys.argv[2]):
            m=re.search(r'seed (\d+) .*right ([\d.]+) .*blocks 3:([\d.]+) 3\':([\d.]+).*move ab [\d.]+/([\d.]+) bc [\d.]+/([\d.]+) cd [\d.]+/([\d.]+)',l); s=int(m[1]); r,b,bp,ab,bc,cd=map(float,m.groups()[1:]); kind='ab' if ab>=.5 and bc<.2 else 'bc' if bc>=.5 and ab<.2 else 'unclear'; ok=r>=.95 and max(b,bp)>=.8
            D=[math.log(v[0]/v[1]) for z in ds for v in [(d['same',s,'dab',z]['.95'],d['same',s,'dbc',z]['.95'])]] if ('same',s,'dab',ds[0]) in d else []
            print('seed',s,'right',r,'block',max(b,bp),'move ab bc cd',ab,bc,cd,'->',kind if ok else 'not usable','| dab',[d['same',s,'dab',z]['.95'] for z in ds] if D else '','dbc',[d['same',s,'dbc',z]['.95'] for z in ds] if D else '','| D','%.2f'%st.mean(D) if D else '')
            if ok and kind!='unclear' and D: G[kind].append(st.mean(D))
        A,B=G['ab'],G['bc']; print('ab first',len(A),['%.2f'%x for x in A],'| bc first',len(B),['%.2f'%x for x in B])
        if len(A)>=3 and len(B)>=3:
            import itertools; X=A+B; o=st.mean(B)-st.mean(A); c=[st.mean(X[i] for i in q)-st.mean(X[i] for i in range(len(X)) if i not in q)>=o-1e-12 for q in itertools.combinations(range(len(X)),len(B))]; print('mean difference %.2f'%o,'| exact permutation test, one-sided p = %.4f'%(sum(c)/len(c)),'| %d arrangements'%len(c))
        else: print('fewer than 3 in a group: undecided')
