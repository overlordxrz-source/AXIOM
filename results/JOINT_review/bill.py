"""Reviewer's own recount of DO_LINKS_PAY from the raw answers of HOLE1.  Own code: nothing imported."""
import json, re, collections, math, random
R="/Users/overlord/Projects/AXIOM/results/HOLE1/"; J=lambda f: json.load(open(R+f+".json"))
raw,calls,cases,out,key,code,cost=J("raw"),{c["id"]:c for c in J("calls")},J("cases"),J("outcomes"),J("code2_key"),J("code2"),J("code2_cost")
print("raw fields",sorted(raw[0]),"| calls",len(raw),"| usable flags",collections.Counter(str(x.get("tools")) for x in raw).most_common(3))
print("key parts",list(key),"| coder tokens",cost,"a rule",round(cost["written"]/cost["rules"],1))
n_rules=collections.Counter(); ln=collections.Counter()
# rules named: counted from the answers themselves
for x in raw:
    c=calls[x["id"]]; parts=re.split(r"(?m)^\W*D(\d+)\W*.*$",x["answer"]); 
    for i in range(1,len(parts)-1,2):
        k=len(re.findall(r"(?m)^\s*\**\s*\d+[\.\)]",parts[i+1])); d=int(parts[i])-1
        if d<len(c["cases"]): n_rules[c["arm"],c["cases"][d]]=k
kc=collections.Counter(); cl=collections.Counter()
for q in code:
    if re.match(r"\w+_\d+_\d+\|\d+\|\d+$",q):
        a,d,_=q.split("|"); c=calls[a]; kc[c["arm"],c["cases"][int(d)]]+=1; cl[c["arm"],c["cases"][int(d)]]+=len(code[q].get("code") or "")
diff=[k for k in set(n_rules)|set(kc) if n_rules[k]!=kc[k]]; print("story x arm cells",len(kc),"cells where my count of rules differs from the coded ones",len(diff),diff[:5])
per=cost["written"]/cost["rules"]; W={};RD={};PR={}
for x in raw:
    c=calls[x["id"]]; n=len(c["cases"])
    for q in c["cases"]: W[c["arm"],q]=x["tokens"]/n; RD[c["arm"],q]=len(c["prompt"])/n
S={(o["arm"],o["case"]):o["out"] for o in out}; kind=[c["kind"] for c in cases]; K=sorted(set(kind)); print("kinds",len(K),collections.Counter(kind)); rng=random.Random(5)
print("outcome words",collections.Counter(o["out"] for o in out))
def tot(a,Q,cost): return {k:(sum(cost(a,q) for q in Q if kind[q]==k),sum(S[a,q]=="solved" for q in Q if kind[q]==k)) for k in K}
def ratio(A,B,w): 
    f=lambda i,X:sum(w[k]*X[k][i] for k in K); return f(0,A)/max(f(1,A),1e-9)*f(1,B)/f(0,B) if f(1,B)>0 else float("nan")
def show(a,z,cost,name):
    Q=[q for q in range(len(cases)) if (a,q) in S and (z,q) in S]; A,B=tot(a,Q,cost),tot(z,Q,cost); one={k:1 for k in K}; r=ratio(A,B,one); bs=[]
    for _ in range(8000):
        w=collections.Counter(rng.choices(K,k=len(K))); bs.append(ratio(A,B,w))
    bs=sorted(x for x in bs if x==x); lo,hi=bs[int(.025*len(bs))],bs[int(.975*len(bs))]
    jk=[math.log(ratio(A,B,{**one,k:0})) for k in K]; m=sum(jk)/12; se=(11/12*sum((x-m)**2 for x in jk))**.5; t=2.201
    f=lambda X,i:sum(X[k][i] for k in K); print(f"  {name:34s} {a:6s} / {z:6s} {len(Q)}: {f(A,0)/f(A,1):6.0f} / {f(B,0)/f(B,1):6.0f} = {r:.3f}  drawn again [{lo:.2f}, {hi:.2f}]  t on 11 (jackknife) [{r*math.exp(-t*se):.2f}, {r*math.exp(t*se):.2f}]  leave one kind out {min(map(math.exp,jk)):.2f}..{max(map(math.exp,jk)):.2f} | per case {f(A,0)/len(Q):.0f} / {f(B,0)/len(Q):.0f}, solved {f(A,1)} / {f(B,1)}, wrong {sum(S[a,q]=='wrong' for q in Q)} / {sum(S[z,q]=='wrong' for q in Q)}")
w1=lambda a,q:W[a,q]+per*kc[a,q]
P=[("inner","again"),("inner","own"),("inner","lot"),("inner","words"),("lot","again"),("words","again"),("own","again"),("untrue","again"),("near","again")]
for a,z in P: show(a,z,w1,"written, as in the note")
r4=lambda a,q:RD[a,q]/4
base=[q for q in range(77)]
print("reading a case (prompt letters / 4):",{a:round(sum(r4(a,q) for q in base if (a,q) in S)/sum((a,q) in S for q in base)) for a in ("again","own","inner","lot","words","near","untrue")})
for a,z in P[:4]+P[4:6]: show(a,z,lambda a,q:w1(a,q)+r4(a,q),"written + namer's reading in full")
for a,z in P[:4]: show(a,z,lambda a,q:w1(a,q)+r4(a,q)/5,"written + a fifth (as registered)")
tl=sum(cl.values()); al=cost["written"]/tl
print("letters of program a rule by arm:",{a:round(sum(cl[k] for k in cl if k[0]==a)/sum(kc[k] for k in kc if k[0]==a)) for a in ("again","own","inner","lot","words","near","untrue")})
for a,z in P[:4]: show(a,z,lambda a,q:W[a,q]+al*cl[a,q],"coding shared out by program length")
first=799+6*per; print("first list (sunk, same for all):",round(first))
for a,z in P[:4]: show(a,z,lambda a,q:w1(a,q)+first,"with the failed first list")
print("naming only, tokens a case:",{a:round(sum(W[a,q] for q in base if (a,q) in W)/sum((a,q) in W for q in base)) for a in ("again","own","inner","lot","words","near","untrue")},"rules a case",{a:round(sum(kc[a,q] for q in base if (a,q) in S)/sum((a,q) in S for q in base),2) for a in ("again","own","inner","lot","words","near","untrue")})
print("void calls left out of the bill:",[(x["id"],x.get("tokens")) for x in J("raw_void")])
inview=lambda a,q: None
