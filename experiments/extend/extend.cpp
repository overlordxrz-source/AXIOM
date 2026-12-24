// EXTEND1. One-place functions on Z_31. Base words: u, the 31 numbers, +, and one-place tables; optional two-place helpers. Words are listed in the order of their probability: cost = 2*log2(1/p), rounded. Without experience the kinds of word (u, number, +, table) are equally likely.
// ./extend PART W FIELD0 FIELDS B      PART 1: the new word (phi unknown; W = how many of the 10 training tables are noise)   PART 2: a helper with two places (phi given)   PART 3: a helper with one place (phi given)
// Bill: 1 per combination of two or one 31-value tables (new or not), 31 per 961-value table. Every arm gets the same 10 fully known training tables and the same total B.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std; const int P=31; typedef array<uint8_t,31> F; typedef array<uint8_t,961> G; typedef long long ll; typedef mt19937_64 R;
template<class A> uint64_t hs(const A&f){uint64_t h=1469598103934665603ull;for(auto x:f){h^=x;h*=1099511628211ull;}h^=h>>29;h*=0xbf58476d1ce4e5b9ull;return h^(h>>32);}
int hb(double p){return max(1,(int)lround(-2*log2(p)));}
struct Lang{vector<F>one;vector<G>two;vector<int>co,ct;int cu,cn,cp;double pr[4]={.25,.25,.25,.25};bool given=true; // pr: u, number, +, phi. given = one[0] is phi with its own share; all other words share 1/5
 void price(){int nw=one.size()+two.size()-given;double z=nw>0&&given?.8:1;cu=hb(pr[0]*z);cn=hb(pr[1]*z/31);cp=hb(pr[2]*z);co.assign(one.size(),0);ct.assign(two.size(),0);for(size_t i=0;i<one.size();i++)co[i]=given?(i==0?hb(pr[3]*z):hb(.2/nw)):hb(pr[3]/nw);for(auto&c:ct)c=hb(.2/nw);}};
struct Ent{F f;int16_t op;uint8_t size;int a,b;ll pos;};              // op 0 u, 1 number, 2 plus, 10+k one-place table k, 100+k two-place helper k
struct List{vector<Ent>e;vector<uint32_t>tab;ll used=0;
 int find(const F&f)const{size_t m=tab.size()-1,i=hs(f)&m;while(tab[i]){if(e[tab[i]-1].f==f)return tab[i]-1;i=(i+1)&m;}return -1;}
 void grow(){size_t n=tab.size()*2;tab.assign(n,0);for(size_t k=0;k<e.size();k++){size_t i=hs(e[k].f)&(n-1);while(tab[i])i=(i+1)&(n-1);tab[i]=k+1;}}
 bool add(const F&f,int op,int s,int a,int b){size_t m=tab.size()-1,i=hs(f)&m;while(tab[i]){if(e[tab[i]-1].f==f)return false;i=(i+1)&m;}tab[i]=e.size()+1;e.push_back({f,(int16_t)op,(uint8_t)s,a,b,used});if(e.size()*2>tab.size())grow();return true;}};
List build(Lang L,ll cap){L.price();List l;l.tab.assign(1024,0);vector<int>st(1,0);F f;for(int n=1;n<400;n++){st.push_back(l.e.size());ll before=l.used;
  if(n==L.cu){for(int i=0;i<P;i++)f[i]=i;l.add(f,0,1,0,0);} if(n==L.cn)for(int k=0;k<P;k++){f.fill(k);l.add(f,1,1,k,0);}
  auto lo=[&](int s){return s<1?0:st[s];};auto hi=[&](int s){return s<1?0:st[s+1];};                 // entries of cost s occupy [st[s],st[s+1])
  for(size_t k=0;k<L.one.size();k++){int s=n-L.co[k];if(s>=1)for(int x=lo(s),X=(s+1<(int)st.size()?hi(s):0);x<X;x++){if(l.used>=cap)return l;l.used++;for(int q=0;q<P;q++)f[q]=L.one[k][l.e[x].f[q]];l.add(f,10+k,l.e[x].size+1,x,0);}}
  for(int i=1;i<n;i++){int j=n-L.cp-i;if(j>=i)for(int x=lo(i),X=hi(i);x<X;x++)for(int y=i==j?x:lo(j),Y=hi(j);y<Y;y++){if(l.used>=cap)return l;l.used++;for(int q=0;q<P;q++){int v=l.e[x].f[q]+l.e[y].f[q];f[q]=v>=P?v-P:v;}l.add(f,2,l.e[x].size+l.e[y].size+1,x,y);}
   for(size_t k=0;k<L.two.size();k++){int j=n-L.ct[k]-i;if(j>=1)for(int x=lo(i),X=hi(i);x<X;x++)for(int y=lo(j),Y=hi(j);y<Y;y++){if(l.used>=cap)return l;l.used++;for(int q=0;q<P;q++)f[q]=L.two[k][l.e[x].f[q]*P+l.e[y].f[q]];l.add(f,100+k,l.e[x].size+l.e[y].size+1,x,y);}}}
  if(l.used==before&&n>200&&(int)l.e.size()==st[n])break;}return l;}
// ---- drawing a field
struct Ex{int op;int v;vector<Ex>k;};                              // op 0 leaf u/x, 3 leaf y, 1 number, 2 plus, 10 phi, 100 helper
Ex draw(R&g,int n,int arity,double pl,bool body){uniform_real_distribution<>U(0,1);if(n==1){if(U(g)<pl)return{body&&U(g)<.5&&arity==2?3:0,0,{}};return{1,(int)(g()%P),{}};}
 if(n==2)return{(!body&&arity==1&&U(g)<.5)?100:10,0,{draw(g,1,arity,pl,body)}};double r=U(g);if(!body&&arity==1&&r<.3)return{100,0,{draw(g,n-1,arity,pl,body)}};if(!body&&arity==2&&r<.4){int i=1+g()%(n-2);return{100,0,{draw(g,i,arity,pl,body),draw(g,n-1-i,arity,pl,body)}};}
 if(U(g)<.45)return{10,0,{draw(g,n-1,arity,pl,body)}};int i=1+g()%(n-2);return{2,0,{draw(g,i,arity,pl,body),draw(g,n-1-i,arity,pl,body)}};}
int ev(const Ex&e,int x,int y,const F&phi,const G&H){switch(e.op){case 0:return x;case 3:return y;case 1:return e.v;case 2:return(ev(e.k[0],x,y,phi,H)+ev(e.k[1],x,y,phi,H))%P;case 10:return phi[ev(e.k[0],x,y,phi,H)];default:{int a=ev(e.k[0],x,y,phi,H),b=e.k.size()>1?ev(e.k[1],x,y,phi,H):0;return H[a*P+b];}}}
int cnt(const Ex&e,int op){int c=e.op==op;for(auto&k:e.k)c+=cnt(k,op);return c;}
bool line(const F&f){for(int i=2;i<P;i++)if((f[i]+f[i-2]+2*P-2*f[i-1])%P)return false;return true;}
bool flat(const G&H,int ar){for(int y=0;y<(ar==2?P:1);y++){F f;for(int x=0;x<P;x++)f[x]=H[x*P+y];if(!line(f))return false;}if(ar==2)for(int x=0;x<P;x++){F f;for(int y=0;y<P;y++)f[y]=H[x*P+y];if(!line(f))return false;}return true;}
// ---- candidates for helpers from explained tables
struct Cand{int ar;F one;G two;int words;double util;ll key;};
F gphi;bool body1(const List&l,int r,int a,int b,G&o,bool&sa,bool&sb,int&w){if(r==a){sa=true;w++;for(int i=0;i<961;i++)o[i]=i/P;return true;}if(r==b){sb=true;w++;for(int i=0;i<961;i++)o[i]=i%P;return true;}const Ent&e=l.e[r];w++;
 if(e.op==0)return false;if(e.op==1){o.fill(e.a);return true;}G p;if(!body1(l,e.a,a,b,p,sa,sb,w))return false;if(e.op==2){G q;if(!body1(l,e.b,a,b,q,sa,sb,w))return false;for(int i=0;i<961;i++)o[i]=(p[i]+q[i])%P;}else for(int i=0;i<961;i++)o[i]=gphi[p[i]];return true;}
void nodes(const List&l,int r,set<int>&s){if(!s.insert(r).second)return;const Ent&e=l.e[r];if(e.op>=2){nodes(l,e.a,s);if(e.op==2||e.op>=100)nodes(l,e.b,s);}}
vector<Cand> cands(const List&l,const vector<int>&tr,ll&bill){map<uint64_t,Cand>M;for(int t:tr){set<int>N;nodes(l,t,N);for(int r:N)if(l.e[r].size>=4){set<int>D;nodes(l,r,D);D.erase(r);vector<int>d(D.begin(),D.end());map<uint64_t,double>best;
   for(size_t i=0;i<d.size();i++)for(int j=-1;j<(int)i;j++){int a=d[i],b=j<0?-1:d[j],w=0;double sv=l.e[r].size-1-l.e[a].size-(b<0?0:l.e[b].size);if(sv<1)continue;G o;bool sa=false,sb=false;bill+=31;if(!body1(l,r,a,b,o,sa,sb,w)||!sa||(b>=0&&!sb))continue;
     int ar=b<0?1:2;if(flat(o,ar))continue;if(ar==2){G q;for(int x=0;x<P;x++)for(int y=0;y<P;y++)q[x*P+y]=o[y*P+x];if(q<o)o=q;}uint64_t h=hs(o)*3+ar;if(!best.count(h)||best[h]<sv)best[h]=sv;if(!M.count(h)){Cand c;c.ar=ar;c.two=o;for(int x=0;x<P;x++)c.one[x]=o[x*P];c.words=w;c.util=-w;c.key=h;M[h]=c;}else M[h].words=min(M[h].words,w);}
   for(auto&b:best)M[b.first].util+=b.second;}}
 vector<Cand>v;for(auto&m:M)v.push_back(m.second);sort(v.begin(),v.end(),[](const Cand&a,const Cand&b){return a.util!=b.util?a.util>b.util:a.key<b.key;});return v;}
Lang with(Lang L,const Cand&c){if(c.ar==1)L.one.push_back(c.one);else L.two.push_back(c.two);return L;}
// score of a language = bits of search saved on the training tables: log2(place in the old list / place in the new list), 'not in the old list' = its end; not found in the new list = 0
int gfound;double hits(const Lang&L,ll c,const vector<F>&T,ll&bill,const vector<ll>&old,int skip=-1){List l=build(L,c);bill+=l.used;double n=0;gfound=0;for(int i=0;i<(int)T.size();i++)if(i!=skip){int k=l.find(T[i]);if(k>=0){gfound++;n+=log2((old[i]+32.)/(l.e[k].pos+32.));}}return n;}
// ---- scoring: ask places in the field's order from the 6th answer on propose the first listed function that fits; a proposal costs one question; all 31 places known = 31 questions
struct Score{int ok,okh,wrong,q,ok2;};
Score score(const vector<const List*>&ls,const vector<F>&X,const vector<char>&hh,const array<int,31>&o,const set<F>*extra=nullptr){Score s{0,0,0,0,0};for(size_t t=0;t<X.size();t++){vector<const F*>c;auto fit=[&](const F&f,int m){for(int i=0;i<m;i++)if(f[o[i]]!=X[t][o[i]])return false;return true;};
   for(auto l:ls)for(auto&e:l->e)if(fit(e.f,6))c.push_back(&e.f);if(extra)for(auto&f:*extra)if(fit(f,6))c.push_back(&f);
   int q=6;bool ok=false;size_t i=0;while(q<P){while(i<c.size()&&!fit(*c[i],q))i++;if(i==c.size()){q=P;break;}q++;s.q++;if(*c[i]==X[t]){ok=true;q--;break;}s.wrong++;q--;i++;while(i<c.size()&&*c[i]==*c[i-1])i++;q++;}
   s.q+=min(q,P);s.ok+=ok;if(ok&&hh[t]){s.okh++;s.ok2+=hh[t]>1;}}return s;}
int main(int ac,char**av){int part=atoi(av[1]),W=atoi(av[2]),f0=atoi(av[3]),nf=atoi(av[4]);ll B=atoll(av[5]);const ll c=B/800;int ar=part==2?2:1;
 for(int fd=f0;fd<f0+nf;fd++){R g(1000003ull*fd+7*part+W);Lang base,Lp;F phi;for(int i=0;i<P;i++)phi[i]=i;do shuffle(phi.begin(),phi.end(),g);while(line(phi));gphi=phi;Lp.one.push_back(phi);G H;H.fill(0);
  if(part>1&&W){Ex b;do{b=draw(g,W,ar,.6,true);for(int x=0;x<P;x++)for(int y=0;y<P;y++)H[x*P+y]=ev(b,x,y,phi,H);}while(cnt(b,10)<2||!cnt(b,0)||(ar==2&&!cnt(b,3))||flat(H,ar));}
  vector<F>T,X;vector<char>hT,hX;set<F>seen;auto task=[&](vector<F>&V,vector<char>&h,int more){while(true){bool uh=part>1&&W&&g()%2;Ex e;if(uh)e=draw(g,(ar==2?3:2)+more+g()%3,ar,.5,false);else e=part>1&&more?draw(g,8+g()%7,0,.5,false):draw(g,(part==1?3:4)+g()%(part==1?6:5),0,.5,false);if(uh&&!cnt(e,100))continue;if(!uh&&!cnt(e,10))continue;F f;for(int x=0;x<P;x++)f[x]=ev(e,x,0,phi,H);if(line(f)||seen.count(f))continue;seen.insert(f);V.push_back(f);h.push_back(min(2,cnt(e,100)));return;}};
  for(int i=0;i<10;i++)task(T,hT,0);for(int i=0;i<20;i++)task(X,hX,part==2?2:3);if(part==1){for(int i=0;i<W;i++)for(auto&v:T[i])v=g()%P;vector<int>pm(10);for(int i=0;i<10;i++)pm[i]=i;shuffle(pm.begin(),pm.end(),g);vector<F>T2;vector<char>h2;for(int i:pm){T2.push_back(T[i]);h2.push_back(i>=W);}T=T2;hT=h2;}int nh=0;int n2=0;for(char h:hX){nh+=h>0;n2+=h>1;}array<int,31>o;for(int i=0;i<P;i++)o[i]=i;shuffle(o.begin(),o.end(),g);
  auto out=[&](const char*n,Score s,ll used,const char*note=""){printf("%d %d %d %s ok %d okh %d of %d wrong %d q %d used %lld twice %d of %d %s\n",part,W,fd,n,s.ok,s.okh,nh,s.wrong,s.q,used,s.ok2,n2,note);};char note[200];
  if(part==1){ // the new word: which table becomes a word?
   auto one=[&](const char*n,const F&w,ll spent,const char*nt=""){Lang L;L.given=false;L.one.push_back(w);List l=build(L,B-spent);out(n,score({&l},X,hX,o),spent+l.used,nt);};
   F r;for(auto&v:r)v=g()%P;one("random",r,0);one("first",T[0],0);
   vector<ll>old(10,B);ll s=0;int bi=0,bf=0;double bh=-1;for(int i=0;i<10;i++){Lang L;L.given=false;L.one.push_back(T[i]);double h=hits(L,B/25,T,s,old,i);if(h>bh){bh=h;bi=i;bf=gfound;}}snprintf(note,200,"others %d noise_word %d",bf,(int)!hT[bi]);one("best",T[bi],s,note);
   {ll u=s;Lang L;L.given=false;L.one.push_back(T[bi]);List l=build(L,3*c);double b0=hits(L,c,T,u,old);u+=l.used;F w=T[bi];double hh=b0;int hf=gfound;for(size_t i=0;i<l.e.size()&&u<B*7/10;i++)if(!line(l.e[i].f)){Lang M;M.given=false;M.one.push_back(l.e[i].f);double h=hits(M,c,T,u,old);if(h>hh){hh=h;hf=gfound;w=l.e[i].f;}}
    Lang M;M.given=false;M.one.push_back(w);List f=build(M,B-u);Score sc=score({&f},X,hX,o);
    // verdicts: 'rule found' or 'nothing found' for the training tables, 10 expressions too long for the budget (15 to 20 words) and 10 noise tables
    int ts=0,tn=0,lg=0,ns=0;int nf=0;for(int i=0;i<10;i++)nf+=f.find(T[i])>=0;for(int i=0;i<10;i++)if(nf>1&&f.find(T[i])>=0)(i<10&&hT[i]?ts:tn)++;for(int i=0;i<10;i++){F q;do{Ex e=draw(g,15+g()%6,0,.5,false);for(int x=0;x<P;x++)q[x]=ev(e,x,0,phi,H);}while(line(q));lg+=f.find(q)>=0;for(auto&v:q)v=g()%P;ns+=f.find(q)>=0;}
    // verdict table: 10 true lines, 10 short expressions with phi, 10 long ones, 10 noise. before = 'outside' by unequal slopes on the first 4 asked places; after = listed in the extended language
    int bef[4]={0,0,0,0},aft[4]={0,0,0,0};vector<char>dh;vector<F>sh;for(int i=0;i<10;i++)task(sh,dh,0);auto outside=[&](const F&q){auto sl=[&](int i,int j){int d=(o[i]-o[j]+P)%P,n=(q[o[i]]-q[o[j]]+P)%P,v=1;while(d*v%P!=1)v++;return n*v%P;};int a=sl(1,0);return sl(2,0)!=a||sl(3,0)!=a;};
    for(int kd=0;kd<4;kd++)for(int i=0;i<10;i++){F q;if(kd==0){int a=1+g()%30,b=g()%P;for(int x=0;x<P;x++)q[x]=(a*x+b)%P;}else if(kd==1)q=sh[i];else if(kd==2)do{Ex e=draw(g,15+g()%6,0,.5,false);for(int x=0;x<P;x++)q[x]=ev(e,x,0,phi,H);}while(line(q));else for(auto&v:q)v=g()%P;bef[kd]+=outside(q);aft[kd]+=nf>1&&f.find(q)>=0;}
    printf("%d %d %d verdicts outside line %d short %d long %d noise %d | rule found line %d short %d long %d noise %d\n",part,W,fd,bef[0],bef[1],bef[2],bef[3],aft[0],aft[1],aft[2],aft[3]);
    snprintf(note,200,"tables %d common %d is_phi %d | verdict rule: short %d of %d, noise %d of %d, long %d of 10, new noise %d of 10",hf,(int)(nf>1),(int)(w==phi),ts,10-W,tn,W,lg,ns);out("rebased",sc,u+f.used,note);}
   {Lang L;L.given=false;L.one=T;List l=build(L,B);out("storeall",score({&l},X,hX,o),l.used);} {Lang L;L.given=false;L.one.push_back(T[0]);List l=build(L,4*B);out("first_x4",score({&l},X,hX,o),l.used);} one("told",phi,0);fflush(stdout);continue;}
  // parts 2 and 3
  {List l=build(Lp,B);out("plain",score({&l},X,hX,o),l.used);} 
  // every arm below spends 2/5 of B on the plain list, keeps it, and learns the frequencies of the old words from the training tables found there
  List E=build(Lp,B*2/5);vector<int>tr;vector<ll>old(10,E.used);for(int i=0;i<10;i++){int k=E.find(T[i]);if(k>=0){tr.push_back(k);old[i]=E.e[k].pos;}}int trh=0;for(int i=0;i<10;i++)trh+=hT[i]>0&&E.find(T[i])>=0;
  Lang Lo=Lp;{double n[4]={1,1,1,1};auto go=[&](auto&self,int r)->void{const Ent&e=E.e[r];n[e.op==0?0:e.op==1?1:e.op==2?2:3]++;if(e.op>=2){self(self,e.a);if(e.op==2)self(self,e.b);}};for(int t:tr)go(go,t);double z=n[0]+n[1]+n[2]+n[3];for(int i=0;i<4;i++)Lo.pr[i]=n[i]/z;}
  if(W){Lang L=Lo;if(ar==1){F h;for(int x=0;x<P;x++)h[x]=H[x*P];L.one.push_back(h);}else L.two.push_back(H);List l=build(L,B-E.used);out("told",score({&E,&l},X,hX,o),E.used+l.used);}
  {List l=build(Lo,B-E.used);snprintf(note,200,"share u %.2f number %.2f plus %.2f phi %.2f",Lo.pr[0],Lo.pr[1],Lo.pr[2],Lo.pr[3]);out("order",score({&E,&l},X,hX,o),E.used+l.used,note);} {List l=build(Lo,4*B-E.used);out("order_x4",score({&E,&l},X,hX,o),E.used+l.used);}
  {Lang L=Lo;for(auto&t:T)L.one.push_back(t);List l=build(L,B-E.used);out("storeall",score({&E,&l},X,hX,o),E.used+l.used);}
  {ll s=E.used;int bi=0;double bh=-1e9;for(int i=0;i<10;i++){Lang L=Lo;L.one.push_back(T[i]);double h=hits(L,3*c,T,s,old,i);if(h>bh){bh=h;bi=i;}}Lang L=Lo;L.one.push_back(T[bi]);List l=build(L,B-s);snprintf(note,200,"bits %.1f",bh);out("besttable",score({&E,&l},X,hX,o),s+l.used,note);}
  ll ub=E.used;vector<Cand>C=cands(E,tr,ub);snprintf(note,200,"explained %zu with_h %d cands %zu",tr.size(),trh,C.size());
  if(C.empty()){List l=build(Lo,B-E.used);Score s=score({&E,&l},X,hX,o);out("compress",s,l.used,"none");out("effect",s,l.used,"none");}
  else{{List l=build(with(Lo,C[0]),B-ub);out("compress",score({&E,&l},X,hX,o),ub+l.used,note);}
   ll u=ub;double bh=-1e9;size_t bi=0;for(size_t i=0;i<C.size()&&u+3*c<B*3/5;i++){double h=hits(with(Lo,C[i]),3*c,T,u,old);if(h>bh){bh=h;bi=i;}}List l=build(with(Lo,C[bi]),B-u);snprintf(note,200,"explained %zu with_h %d cands %zu bits %.1f arity %d words %d",tr.size(),trh,C.size(),bh,C[bi].ar,C[bi].words);out("effect",score({&E,&l},X,hX,o),u+l.used,note);}
  {ll u=ub;double bh=-1e9;int bi=-1;for(size_t i=0;i<C.size()&&u+3*c<B*3/5;i++)if(C[i].ar==1){double h=hits(with(Lo,C[i]),3*c,T,u,old);if(h>bh){bh=h;bi=i;}}List l=build(bi<0?Lo:with(Lo,C[bi]),B-u);snprintf(note,200,"bits %.1f",bh);out("effect_part",score({&E,&l},X,hX,o),u+l.used,note);}
  if(part>1&&W){G H2;Ex b;do{b=draw(g,W,ar,.6,true);for(int x=0;x<P;x++)for(int y=0;y<P;y++)H2[x*P+y]=ev(b,x,y,phi,H2);}while(cnt(b,10)<2||!cnt(b,0)||(ar==2&&!cnt(b,3))||flat(H2,ar));swap(H,H2);vector<F>T2;vector<char>h2;for(int i=0;i<10;i++)task(T2,h2,0);swap(H,H2);
   vector<int>t2;vector<ll>o2(10,E.used);for(int i=0;i<10;i++){int k=E.find(T2[i]);if(k>=0){t2.push_back(k);o2[i]=E.e[k].pos;}}ll u=E.used;vector<Cand>D=cands(E,t2,u);double bh=-1e9;size_t bi=0;for(size_t i=0;i<D.size()&&u+3*c<B*3/5;i++){double h=hits(with(Lo,D[i]),3*c,T2,u,o2);if(h>bh){bh=h;bi=i;}}
   List l=build(D.empty()?Lo:with(Lo,D[bi]),B-u);snprintf(note,200,"bits %.1f",bh);out("foreign",score({&E,&l},X,hX,o),u+l.used,note);}
  if(part==2&&(W==9||W==11)&&C.size()){Score m{-1,0,0,0,0};int tr1=0;G Hs;for(int x=0;x<P;x++)for(int y=0;y<P;y++)Hs[x*P+y]=H[y*P+x];for(auto&k:C){tr1|=k.ar==2&&(k.two==H||k.two==Hs);List l=build(with(Lo,k),B-ub);Score s=score({&E,&l},X,hX,o);if(s.ok>m.ok)m=s;}snprintf(note,200,"h_among_candidates %d",tr1);out("hindsight",m,B,note);}
  { // blind definer: every helper in order of length, tested like 'effect'
   ll u=E.used;double bh=-1e9;Cand b;int tried=0;set<uint64_t>S;vector<vector<G>>V(1);set<uint64_t>Z;vector<G>v1;G o1;for(int i=0;i<961;i++)o1[i]=i/P;v1.push_back(o1);if(ar==2){for(int i=0;i<961;i++)o1[i]=i%P;v1.push_back(o1);}for(int k=0;k<P;k++){o1.fill(k);v1.push_back(o1);}for(auto&x:v1)Z.insert(hs(x));V.push_back(v1);
   for(int n=2;n<12&&u<B*7/10;n++){V.push_back({});auto take=[&](const G&q){u+=31;if(!Z.insert(hs(q)).second)return;V[n].push_back(q);G t;for(int x=0;x<P;x++)for(int y=0;y<P;y++)t[x*P+y]=q[y*P+x];if(ar==2&&S.count(hs(t)))return;S.insert(hs(q));bool dx=false,dy=false;for(int x=0;x<P;x++)for(int y=0;y<P;y++){dx|=q[x*P+y]!=q[y];dy|=q[x*P+y]!=q[x*P];}if(!dx||(ar==2&&!dy)||flat(q,ar))return;Cand k;k.ar=ar;k.two=q;for(int x=0;x<P;x++)k.one[x]=q[x*P];k.words=n;double h=hits(with(Lo,k),c,T,u,old);tried++;if(h>bh){bh=h;b=k;}};
     for(size_t i=0;i<V[n-1].size()&&u<B*7/10;i++){for(int q=0;q<961;q++)o1[q]=phi[V[n-1][i][q]];take(o1);}
     for(int i=1;i<n-1&&u<B*7/10;i++){int j=n-1-i;if(j<i)break;for(size_t x=0;x<V[i].size()&&u<B*7/10;x++)for(size_t y=i==j?x:0;y<V[j].size()&&u<B*7/10;y++){for(int q=0;q<961;q++)o1[q]=(V[i][x][q]+V[j][y][q])%P;take(o1);}}}
   List l=build(tried?with(Lo,b):Lo,B-u);snprintf(note,200,"tried %d bits %.1f words %d",tried,bh,tried?b.words:0);out("blind",score({&E,&l},X,hX,o),u+l.used,note);}
  { // editor: explained expressions with one, then two places replaced by anything short
   set<F>S;ll u=E.used;struct Tr{vector<int>id;vector<array<int,2>>k;vector<int>op;vector<int>par;};vector<Tr>Q;for(int t:tr){Tr q;auto go=[&](auto&self,int r,int p)->int{int me=q.id.size();q.id.push_back(r);q.k.push_back({-1,-1});q.op.push_back(E.e[r].op);q.par.push_back(p);if(E.e[r].op>=2){int a=self(self,E.e[r].a,me);q.k[me][0]=a;if(E.e[r].op==2){int b=self(self,E.e[r].b,me);q.k[me][1]=b;}}return me;};go(go,t,-1);Q.push_back(q);}
   auto evt=[&](const Tr&q,int i1,int r1,int i2,int r2){auto go=[&](auto&self,int n)->F{if(n==i1)return E.e[r1].f;if(n==i2)return E.e[r2].f;if(q.op[n]<2)return E.e[q.id[n]].f;F a=self(self,q.k[n][0]);if(q.op[n]==2){F b=self(self,q.k[n][1]);for(int i=0;i<P;i++)a[i]=(a[i]+b[i])%P;}else for(int i=0;i<P;i++)a[i]=phi[a[i]];return a;};return go(go,0);};
   vector<int>w;for(int s=1;s<=5;s++)for(size_t i=0;i<E.e.size();i++)if(E.e[i].size==s)w.push_back(i);int n5=w.size(),n3=0,n4=0;for(int i:w){n4+=E.e[i].size<=4;n3+=E.e[i].size<=3;}for(auto&q:Q)for(size_t i=0;i<q.id.size();i++)for(int r=0;r<n5&&u<B*7/10;r++){u++;S.insert(evt(q,i,w[r],-1,-1));}
   for(int lim:{n3,n4}){vector<vector<array<int,2>>>pr;size_t mx=0;for(auto&q:Q){vector<array<int,2>>v;for(int i=0;i<(int)q.id.size();i++)for(int j=i+1;j<(int)q.id.size();j++){int a=j;while(a>=0&&a!=i)a=q.par[a];if(a<0)v.push_back({i,j});}shuffle(v.begin(),v.end(),g);mx=max(mx,v.size());pr.push_back(v);}
     for(size_t m=0;m<mx&&u<B*7/10;m++)for(size_t t=0;t<Q.size();t++)if(m<pr[t].size())for(int x=0;x<lim&&u<B*7/10;x++)for(int y=0;y<lim&&u<B*7/10;y++){u++;S.insert(evt(Q[t],pr[t][m][0],w[x],pr[t][m][1],w[y]));}}
   List l=build(Lo,B-u);out("editor",score({&E,&l},X,hX,o,&S),u+l.used);}
  fflush(stdout);}}
