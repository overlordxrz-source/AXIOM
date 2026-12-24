// BOOT, toy: the inventor uses the strategy it found on its own search for strategies. ./boot WORDS SEED KMAX
// The strategy to invent: for a,b: M[k1(a,b),k2(a,b)]<-b ; for y: C[y]<-y ; for x: propose (x,C[M[e1(t,x),e2(t,x)]]). PROBLEM is NOT a word here, so each new formula needs its own strategy.
// It is right if k1(a,b)=e1(PROBLEM(a,b),a) and k2(a,b)=e2(PROBLEM(a,b),a): writing must agree with reading. Finding agreeing halves is a "find the pair" problem with PROBLEM = "is equal".
#define NOMAIN
#include "flat.cpp"
int spec(R&r,const Lib&B,int n){while(true){int i=B.st[n]+r()%(B.st[n+1]-B.st[n]);if(uses(B,i,0)&&uses(B,i,1))return i;}}
int main(int ac,char**av){int n=atoi(av[1]);R r(atoi(av[2]));int km=atoi(av[3]);Lib B=lib(9,false),K1=lib(1,false);
 // the strategy found by listing in the flat language (practice seed 1): for x: T1[x]<-x; for a,b: T2[a,PROBLEM(a,b)]<-b; for x: propose (x,T1[T2[x,t]])
 SW=true;Bank*ba=new Bank(bank({1},{},1));Bank*bb=new Bank(bank({1,2},{},3));Bank*be=new Bank(bank({0,1},{{2,1}},3));auto fi=[&](Bank*b,int op,int x,int y,int tab){for(int i=0;i<(int)b->e.size();i++){auto&e=b->e[i];if(e.op==op&&(op<3||(b->e[e.a].op==x&&b->e[e.b].op==y&&e.tab==tab)))return i;}return -1;};
 Pg F{};F.ns=2;F.s[0]={3,fi(ba,1,0,0,0),0,0,ba};F.s[1]={2,fi(bb,1,0,0,0),fi(bb,5,1,2,0),1,bb};F.end=1;F.e1=fi(be,7,1,0,1);F.t1=0;F.flip=0;F.eb=be;printf("found strategy: %s\n",show(F).c_str());
 SW=false;World w;do w=make(r,1,K1,K1,B,spec(r,B,n),200,4);while(!uses(B,w.spec,0));printf("formula %s\n",str(B,w.spec,"x","y").c_str());
 World tiny=w;tiny.L.resize(12);tiny.T.clear();{ll z=0;bool ok=true;for(int i=0;i<3;i++)tiny.T.push_back(evv(tiny,B,tiny.spec,tiny.L[3*i],tiny.L[5*i+1],nullptr,ok,z));}
 Bank*kb=new Bank(bank({1,2},{},km)),*eb0=new Bank(bank({0,1},{},km));ll bill=0;V sa,sb;for(int q=0;q<4;q++){sa[q]=r()%P;sb[q]=r()%P;}bool ok=true;V st=evv(w,B,w.spec,sa,sb,nullptr,ok,bill);bill*=4;
 Run val(w,true,1ll<<60);auto sig=[&](Bank*b,int i,bool read){V v;for(int q=0;q<4;q++){U z=val.ev(*b,i,1u<<st[q],1u<<(read?sa[q]:sa[q]),1u<<sb[q]);v[q]=__builtin_ctz(z);}return v;};
 // test one complete strategy; charged like every other
 auto test=[&](int k1,int k2,int e1,int e2,ll&u){Bank eb=*eb0;eb.e.push_back({7,e1,e2,1,0,0});Pg p{};p.ns=2;p.s[0]={3,F.s[0].k1,0,0,ba};p.s[1]={2,k1,k2,1,kb};p.end=1;p.e1=eb.e.size()-1;p.t1=0;p.eb=&eb;Run q(tiny,true,40000);int d=q.go(p);u+=min(q.u,40000ll);if(d<3)return false;Run g(w,true,400000);d=g.go(p);u+=min(g.u,400000ll);if(d<4)return false;printf("   strategy: %s\n",show(p).c_str());return true;};
 // A. self-applied: halves of growing size, agreeing halves found by the strategy itself
 bool done=false;int match=0;ll tested=0;vector<pair<int,int>>M;for(int s=1;s<=km&&!done;s++){vector<int>ki,ei;for(int z=1;z<=s;z++){for(int i:kb->by[z])ki.push_back(i);for(int i:eb0->by[z])if(z<=5)ei.push_back(i);}World q;q.d=w.d;for(int i=0;i<P;i++)for(int j=0;j<P;j++)q.d.g[i][j]=i==j;q.B=B;q.K=q.E=K1;q.spec=-1;for(int i=B.st[3];i<B.st[4];i++)if(str(B,i,"x","y")=="g(x,y)")q.spec=i;
   for(int i:ei)q.L.push_back(sig(eb0,i,true));YL.clear();for(int i:ki)YL.push_back(sig(kb,i,false));for(int i:ki)bill+=4*kb->e[i].n;for(int i:ei)bill+=4*eb0->e[i].n;
   // all agreeing pairs: the strategy proposes, equality checks; one pair per reading half is kept per call, so list them through the same program with one reader at a time
   vector<V>X=q.L;M.clear();q.T={V{1,1,1,1}};for(size_t x=0;x<X.size();x++){q.L={X[x]};if(x==0){Run g(q,true,1ll<<60);g.go(F);bill+=g.u;}else{Run g(q,true,1ll<<60);ll full=0;g.go(F);full=g.u;ll table=P*P*3+8*(ll)YL.size();bill+=max(0ll,full-table);}
     for(size_t y=0;y<YL.size();y++)if(YL[y]==X[x]){M.push_back({ki[y],ei[x]});}}
   match=M.size();YL.clear();sort(M.begin(),M.end(),[&](auto&a,auto&b){return kb->e[a.first].n+eb0->e[a.second].n<kb->e[b.first].n+eb0->e[b.second].n;});
   for(int tot=0;tot<(int)M.size()*2&&!done;tot++)for(int i=0;i<=tot/2&&!done;i++){int j=tot-i;if(j>=(int)M.size()||i==j)continue;if(kb->e[M[i].first].n<s&&kb->e[M[j].first].n<s)continue;tested++;if(tested>3000)break;done=test(M[i].first,M[j].first,M[i].second,M[j].second,bill);}
   printf("self-applied, halves up to %d words: %zu written, %zu read, %d agree, tested %lld, bill %lld%s\n",s,ki.size(),ei.size(),match,tested,bill,done?"  FOUND":"");fflush(stdout);if(tested>3000)break;}
 // B. learner with the earlier find as a template with one hole: M[a,?]<-b, read M[x,t]
 {ll u=0;int tr=0;bool d=false;int a=0,x=1,t=0;for(int z=1;z<=km&&!d;z++)for(int i:kb->by[z]){tr++;if((d=test(a,i,x,t,u)))break;}printf("template with one hole: tried %d, bill %lld%s\n",tr,u,d?"  FOUND":"");}
 // C. blind listing inside the same family, by total size; stops at a limit, then only the count is given
 {ll u=0,tr=0;bool d=false;ll cap=ac>4?atoll(av[4]):300000000;double left=0;int need=0;for(int s=4;s<=km+3&&!d;s++)for(int a=1;a<=s-3&&!d;a++)for(int b=1;a+b<=s-2&&!d;b++)for(int c=1;a+b+c<=s-1&&!d;c++){int e=s-a-b-c;if(a>km||b>km||c>km||e>km)continue;if(u>cap){left+=(double)kb->by[a].size()*kb->by[b].size()*eb0->by[c].size()*eb0->by[e].size();continue;}need=s;for(int i:kb->by[a])for(int j:kb->by[b])for(int k:eb0->by[c]){if(d||u>cap)break;for(int l:eb0->by[e]){tr++;if((d=test(i,j,k,l,u))||u>cap)break;}}}printf("blind listing in the family: tried %lld up to size %d, bill %lld%s, not yet tried up to size %d: about %.3g\n",tr,need,u,d?"  FOUND":" (limit)",km+3,left);}
}
