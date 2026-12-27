"""In which tries was the true pair (look of one note with the move of the other) applied to the machine's own tests, by the tries' own pairs? Independent check: does the true view with the true move survive the tried pairs, and how many table entries were still unread at the end?"""
import json
R='/Users/overlord/Projects/AXIOM/'; N=4096
rev=lambda x:sum(((x>>i)&1)<<(11-i) for i in range(12))
look={'mirror':rev,'crossings':lambda x:x^(x>>1),'heap':lambda x:x*(x+1)//2%N,'street':lambda x:x//2 if x%2==0 else 4095-(x-1)//2,'grid':lambda x:64*(x%64)+x//64}
M=json.load(open(R+'results/BOXES/key.json'))['machines']
def entries(m,asked):
    l=look[m['look']]; k=m['move']; inv={l(x):x for x in range(N)}
    def key(y):
        return {'steady':[0],'jump':[y%16],'digits':[(0,y>>8),(1,(y>>4)&15),(2,y&15)],'belt':[(y>>4)&15]}[k]
    have={z for x,_ in asked for z in key(l(x))}
    # entries needed for the million strokes from each start (whole circle of the start)
    need=set(); full=[]
    for s in m['starts']:
        x=s; seen=set(); nd=set()
        while x not in seen: seen.add(x); nd|=set(key(l(x))); x=m['tab'][x]
        need|=nd; full.append(len(nd-have))
    return len(have),len(need),full
for n,f in dict(habit_spoiled='results/SEEK1/habit_spoiled.json',habit='results/SEEK1/habit.json',pointer='results/SEEK1/pointer.json',form='results/BOXES/hint.json').items():
    d=json.load(open(R+f)); A={a['id']:a['r'] for a in d['answers']}
    for t in sorted(d['tries'],key=lambda t:t['m']):
        m=M[t['m']]; h,nd,miss=entries(m,t['asked']); print(f"{n:14s} {t['m']} {m['look']}+{m['move']:7s} {A[t['id']]['verdict']:8s} tests {len(t['asked']):2d} | table entries read {h} of {nd} needed; unread per start {miss}")
