"""MATCH1, looked at AFTER the result (exploratory, decides nothing).  python3 -B match1_look.py"""
import json,os
from match1 import O,S,Q,clean,test
F={k:set(v) for k,v in json.load(open(O+'found.json')).items()}; N={a:set(v) for a,v in json.load(open(S+'hits.json')).items()}; K={q['q'] for q in Q if q['card'] in clean()}; A=set(range(206))
# names lost by the reader fault and graded later count as named
key=json.load(open(S+'items5_key.json')); G={x['item']:set(map(int,x['same'])) for x in json.load(open(S+'grader_5/grades.json'))}
for i,k in key.items():
    for j,(b,nm,w) in enumerate(k['names']):
        if w=='new' and j+1 in G[int(i)]: N[b].add(k['q'])
asked=N['D1']|N['D2']; every=set().union(*N.values()); link={q['q']:q['card'] for q in Q}
def share(P,E): return f'{len(P&E)} of {len(E)} ({len(P&E)/max(1,len(E)):.2f})'
for n,E in(('named when asked twice',asked),('not named when asked twice',A-asked),('named in none of five ways',A-every)):
    for t,Z in(('all',E),('names share no stem',E&K)): print(f'{n:28s} {t:20s}',{w:share(F[w],Z) for w in('reader bare','reader plain','words bare','words plain')})
both={link[q] for q in A}; un={c for c in both if not {q for q in A if link[q]==c}&asked}; print('links neither side of which was named when asked twice',len(un),'| found from at least one side by the reader, bare',len({link[q] for q in F['reader bare']}&un),'plain',len({link[q] for q in F['reader plain']}&un))
print('sides found: reader bare or plain',len(F['reader bare']|F['reader plain']),'| only bare',len(F['reader bare']-F['reader plain']),'| only plain',len(F['reader plain']-F['reader bare']),'| neither',len(A-F['reader bare']-F['reader plain']))
