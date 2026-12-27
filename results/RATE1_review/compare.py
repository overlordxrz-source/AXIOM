"""Own code: verdicts parsed from judged.json, compared with the reviewer's; confirmed pairs and rate counted anew."""
import json, re, itertools, collections
B='/Users/overlord/Projects/AXIOM/results/'
R=B+'RATE1/'; V=B+'RATE1_review/'
I=json.load(open(R+'notes.json')); D=json.load(open(R+'pool.json')); P=[tuple(p) for p in D['pairs']]; G={k:{tuple(p) for p in v} for k,v in D['groups'].items()}
order=[tuple(p) for p in json.load(open(V+'order.json'))]
mine={order[q]:('NONE','-','') for q in range(56,181)}
for f in ('mine_a.txt','mine_b.txt'):
    for l in open(V+f):
        w=l.split(None,3)
        if w and w[0].isdigit(): mine[order[int(w[0])]]=(w[1], w[2] if len(w)>2 else '-', w[3].strip() if len(w)>3 else '')
J=collections.defaultdict(dict); dup=0
for x in json.load(open(R+'judged.json')):
    who=x['id'].split()[0]
    for l in x['answer'].splitlines():
        c=[s.strip(' *`') for s in l.split('|')]
        if len(c)>=2 and re.search(r'\d+',c[0]) and c[1] in('SAME','PART','NONE'):
            p=P[int(re.search(r'\d+',c[0])[0])]; dup+=p in J[who]; J[who][p]=(c[1],c[2] if len(c)>2 else '')
blind=[i for i,x in enumerate(I) if x['sort']=='blind']; N=len(blind)*(len(blind)-1)//2; bs=set(blind)
C=sorted(p for p in P if set(p)<=bs and J['sonnet'][p][0]==J['opus'][p][0]=='SAME')
if __name__=='__main__':
    print('verdicts',{k:len(v) for k,v in J.items()},'double',dup,'blind notes',len(blind),'pairs',N,'confirmed',len(C),'one in',round(N/len(C)),'notes in them',len({i for p in C for i in p}))
    f=lambda p:' '.join(g for g in G if p in G[g])
    for name,S in (('all blind pool',[p for p in P if set(p)<=bs]),('readers',sorted(G['readers'])),('lot',sorted(G['lot'])),('planted',sorted(G['planted'])),('sisters',sorted(G['sisters']))):
        S=list(S); print(f"{name:15s} n={len(S)} SAME: sonnet {sum(J['sonnet'][p][0]=='SAME' for p in S)} opus {sum(J['opus'][p][0]=='SAME' for p in S)} both {sum(J['sonnet'][p][0]==J['opus'][p][0]=='SAME' for p in S)} mine {sum(mine[p][0]=='SAME' for p in S)} all three {sum(J['sonnet'][p][0]==J['opus'][p][0]==mine[p][0]=='SAME' for p in S)}")
    print('\nconfirmed, or SAME by any of the three:')
    for p in P:
        if set(p)<=bs and 'SAME' in (J['sonnet'][p][0],J['opus'][p][0],mine[p][0]):
            a,b=p; print(('C ' if p in C else '- ')+f"{p} {I[a]['field']} / {I[b]['field']} | {I[a]['writer'][0]}{I[a]['arm'][0]} {I[b]['writer'][0]}{I[b]['arm'][0]} | S {J['sonnet'][p][0]} O {J['opus'][p][0]} me {mine[p][0]} {mine[p][1]} | {f(p)} | {mine[p][2]} || {J['opus'][p][1]}")
