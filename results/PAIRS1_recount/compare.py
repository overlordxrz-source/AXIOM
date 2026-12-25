# compares count files of the first program with the recount: every label, companion and pair.  python3 -B compare.py FIRST[,FIRST..] RECOUNT[,RECOUNT..]
import sys
from collections import Counter
def rd(fs):
    C,L={},{}
    for f in fs.split(','):
        end=False
        for l in open(f):
            if l[:2]=='C ': _,i,s=l.rstrip('\n').split(' ',2); assert C.setdefault(int(i),s)==s
            elif l[:2]=='L ':
                h,x=l.rstrip('\n').rsplit(' |',1); w=h.split(' ',8); assert int(w[1]) not in L; L[int(w[1])]=(w[2],x.split(),w[8])
            elif l.startswith('finished'): end=True
        assert end,f+' not finished'
    return C,L
(C1,L1),(C2,L2)=rd(sys.argv[1]),rd(sys.argv[2]); assert C1==C2 and sorted(L1)==sorted(L2) and all(L1[i][2]==L2[i][2] for i in L1),'companions or loops differ'
for n,L in(('first  ',L1),('recount',L2)): print(n,'loops',len(L),'labels',sorted(Counter(x[0] for x in L.values()).items()),'single companions',sum(len(x[1]) for x in L.values() if x[0]=='1'),'pairs',sum(len(x[1]) for x in L.values() if x[0]=='2'))
d=[i for i in L1 if L1[i]!=L2[i]]; print('loops that differ',len(d),'| other label',sum(L1[i][0]!=L2[i][0] for i in d),Counter(L1[i][0]+'->'+L2[i][0] for i in d if L1[i][0]!=L2[i][0]),'| same label: only in first',sum(len(set(L1[i][1])-set(L2[i][1])) for i in d if L1[i][0]==L2[i][0]),'only in recount',sum(len(set(L2[i][1])-set(L1[i][1])) for i in d if L1[i][0]==L2[i][0]))
for i in d[:int(sys.argv[3]) if len(sys.argv)>3 else 8]: print(' ',i,L1[i][2],'|',L1[i][0],' '.join(L1[i][1])[:80],'|',L2[i][0],' '.join(L2[i][1])[:80])
