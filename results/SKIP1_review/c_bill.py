"""The table 'general bill of a link' against a pair-by-pair bill, and two tries at the ceiling of SKIP_REASONS."""
import random
r=random.Random(6)
def check(true,s,k,k1): return s-k if true else -k1                       # what one checked pair earns
def bill(p,h,f,s,k,k1,D,t,job,N=400000):
    e=0
    for _ in range(N):
        true=r.random()<p; says=r.random()<(h if true else f); e-=t
        if job=="sieve": e+=check(true,s,k,k1) if says else 0             # only what the finder names is checked
        if job=="judge": e+=((s if true else -D) if says else check(true,s,k,k1))   # what it names is trusted, the rest checked as before
    return e/N
print("D = what a trusted stranger costs more than having no link at all")
for a in ((.1,1,.1,10,1,10,10.5,0),(.5,.8,.2,8,3,0,14,0),(.3,.9,.1,10,2,4,30,.1)):
    p,h,f,s,k,k1,D,t=a; al=p*(s-k)-(1-p)*k1; print(dict(zip(("p","h","f","s","k","k'","D","t"),a)))
    print("   sieve: note %.3f, counted %.3f"%(p*h*(s-k)-(1-p)*f*k1-t,bill(*a,"sieve")),"| judge on top of checking all: note %.3f, counted %.3f, with the saved failed checks p h k - (1-p) f (D - k') - t = %.3f"%(p*h*k-(1-p)*f*D-t,bill(*a,"judge")-al,p*h*k-(1-p)*f*(D-k1)-t))
print("point (a), family of the note, r = 3, finder right in .8 of the cases on both sides: p h r - (1-p) f (L-2r)")
for p,L in ((.5,15),(.5,20),(.8,20),(.8,50),(.1,20)): print(f"   p {p} L {L}: {p*.8*3-(1-p)*.2*(L-6):+.2f}", "(trusting everybody is already best)" if (1-p)*(L-3)<3 else "")
print("ceiling: one way, one-off work E = 10 prices, then every one of 1,000 questions is settled. Knowing solver pays 10.")
print("   unfinished work kept:",10+10,"-> ratio 2.0 | unfinished work thrown away after each question:",2*1000,"-> ratio",2*1000/10,"(claimed ceiling 2)")
def side(ks,c): k=min(ks); return min(len(ks)*k,len(ks)*c+c) if k<=c else len(ks)*c+c
w=0
for _ in range(200000): m=r.randint(1,7); c=1; ks=[r.choice((r.random()*2,1e9)) for _ in range(m)]; w=max(w,side(ks,c)/min(min(ks),c)/(m+1))
print("   independent ways, side by side, 200,000 lots: largest (bill ratio)/(m+1) =",round(w,4))
