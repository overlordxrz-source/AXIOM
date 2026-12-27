import subprocess,statistics as S
X='/private/tmp/claude-501/s/723110316957/scratchpad/rivals3'
print('means over 200 worlds (100 at depth 8, 9); bill in looks and in "one multiplication-and-addition = 1", the unit of the direct finder; scoring a new place in the view = 9 (3 products of 3), or 3 if only the moved part is scored anew')
print('p depth | memory randorder twoended commutingF | view: looks, new places scored | direct finder bill as in the text (36+159+looks), with scoring 9, with scoring 3 | list in full, giving up early (sums of 3 products) | by parts, looks | direct pays against memory in % of worlds: text bill, with scoring 9 ; against two-ended: text bill, scoring 9')
for p in (31,53):
    for e in ('100','110','111','211','221','222','322','332','333'):
        W=100 if e in('332','333') and p==53 else 200
        if p==31 and e in('322','332','333'): continue
        L=[l.split() for l in subprocess.run([X,str(p),e,str(W),'7'],capture_output=True,text=True).stdout.splitlines()]; h=L[0]; R=[dict(zip(h,map(int,x))) for x in L[1:]]
        m=lambda k:S.mean(r[k] for r in R); D=sum(map(int,e))
        a=[36+159+r['view'] for r in R]; b=[x+9*r['viewscored'] for x,r in zip(a,R)]; c=[x+3*r['viewscored'] for x,r in zip(a,R)]
        pc=lambda z,k:100*sum(x<r[k] for x,r in zip(z,R))//len(R)
        print(f"{p} {D} | {m('mem'):.0f} {m('randorder'):.0f} {m('twoended'):.0f} {S.mean(r['commuteF'] for r in R if r['okF']):.0f} | {m('view'):.0f}, {m('viewscored'):.0f} | {S.mean(a):.0f}, {S.mean(b):.0f}, {S.mean(c):.0f} | {m('list_full'):.0f}, {m('list_early'):.0f}, with 1 probe {m('early1'):.0f} | {m('byparts'):.0f} | {pc(a,'mem')} {pc(b,'mem')} ; {pc(a,'twoended')} {pc(b,'twoended')}   (commuting ok {sum(r['okF'] for r in R)}/{len(R)})",flush=True)
