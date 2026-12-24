// independent rebuild for the review of EXTEND1, part 2. own generator, own lister, own arms.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <map>
#include <array>
#include <set>
#include <string>
#include <algorithm>
#include <memory>
#include <functional>
using namespace std; typedef long long ll; typedef unsigned long long ull; const int Q=31;
struct T1{unsigned char v[Q];bool operator==(const T1&o)const{return!memcmp(v,o.v,Q);}};
typedef vector<unsigned char> T2; // 961, [x*31+y]
ull mix(ull z){z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
template<class V>ull hsh(const V&v,int n){ull h=88172645463325252ULL;for(int i=0;i<n;i++)h=mix(h+v[i]+0x9e3779b97f4a7c15ULL);return h;}
inline ull h1(const T1&t){ull a,b,c,d=0;memcpy(&a,t.v,8);memcpy(&b,t.v+8,8);memcpy(&c,t.v+16,8);memcpy(&d,t.v+24,7);return mix(mix(mix(a+0x9e37)+b)+c*3+mix(d+77));}
struct Rng{ull s;ull n(){s+=0x9e3779b97f4a7c15ULL;return mix(s);}int in(int k){return n()%k;}double u(){return(n()>>11)*0x1p-53;}};
// ---- expressions as trees
enum{U,NUM,ADD,PHI,HLP,VY};
struct Node{int k,c;vector<Node>s;};
Node leaf(Rng&r,double pv,bool body){if(r.u()<pv)return{(body&&r.in(2))?VY:U,0,{}};return{NUM,r.in(Q),{}};}
// mode 0: phi,+ ; 1: with two-place helper ; 2: body of the helper
Node gen(Rng&r,int n,int mode,double pv){if(n==1)return leaf(r,pv,mode==2);if(n==2)return{PHI,0,{gen(r,1,mode,pv)}};
 if(mode==1&&r.u()<.4){int i=1+r.in(n-2);Node a=gen(r,i,mode,pv),b=gen(r,n-1-i,mode,pv);return{HLP,0,{a,b}};}
 if(r.u()<.45)return{PHI,0,{gen(r,n-1,mode,pv)}};int i=1+r.in(n-2);Node a=gen(r,i,mode,pv),b=gen(r,n-1-i,mode,pv);return{ADD,0,{a,b}};}
int count(const Node&e,int k){int c=e.k==k;for(auto&s:e.s)c+=count(s,k);return c;}
int eval(const Node&e,int x,int y,const T1&phi,const T2&H){switch(e.k){case U:return x;case VY:return y;case NUM:return e.c;case ADD:return(eval(e.s[0],x,y,phi,H)+eval(e.s[1],x,y,phi,H))%Q;case PHI:return phi.v[eval(e.s[0],x,y,phi,H)];}return H[eval(e.s[0],x,y,phi,H)*Q+eval(e.s[1],x,y,phi,H)];}
bool isline(const unsigned char*f,int st){int d=(f[st]-f[0]+Q)%Q;for(int i=1;i<Q;i++)if((f[i*st]-f[(i-1)*st]+Q)%Q!=d)return false;return true;}
bool flat2(const T2&H){bool a=true,b=true;for(int i=0;i<Q;i++){a&=isline(&H[i],Q);b&=isline(&H[i*Q],1);}return a&&b;}
// ---- language and listing
struct Price{double u=.25,n=.25,p=.25,f=.25;};
struct Lang{Price p;vector<T1>one;vector<T2>two;};           // extra words beside phi share 1/5
int bits2(double p){return max(1,(int)lround(-2*log2(p)));}
struct E{T1 t;unsigned char k;short w;int a,b,pos;short sz,cost;};
struct List{vector<E>e;vector<int>tab;vector<int>st;ll used=0;
 int find(const T1&t)const{size_t m=tab.size()-1,i=h1(t)&m;for(;tab[i]>=0;i=(i+1)&m)if(e[tab[i]].t==t)return tab[i];return -1;}
 void put(const E&x){size_t m=tab.size()-1,i=h1(x.t)&m;for(;tab[i]>=0;i=(i+1)&m)if(e[tab[i]].t==x.t)return;tab[i]=e.size();e.push_back(x);if(e.size()*2>tab.size()){tab.assign(tab.size()*2,-1);m=tab.size()-1;for(size_t j=0;j<e.size();j++){i=h1(e[j].t)&m;while(tab[i]>=0)i=(i+1)&m;tab[i]=j;}}}};
List mk(const Lang&L,const T1&phi,ll cap){List l;l.tab.assign(4096,-1);int nw=L.one.size()+L.two.size();double z=nw?.8:1;int cu=bits2(L.p.u*z),cn=bits2(L.p.n*z/31),ca=bits2(L.p.p*z),cf=bits2(L.p.f*z),cw=nw?bits2(.2/nw):0;
 l.st.assign(2,0);auto from=[&](int c){return c>=1?l.st[c]:0;};auto to=[&](int c){return c>=1?l.st[c+1]:0;};E x;
 for(int c=1;c<300;c++){ // st[c]..st[c+1] = entries of cost c
  x.cost=c;auto tick=[&]{if(l.used>=cap)return false;l.used++;return true;};
  if(c==cu){for(int i=0;i<Q;i++)x.t.v[i]=i;x.k=U;x.sz=1;x.a=x.b=x.w=0;x.pos=l.used;l.put(x);}
  if(c==cn)for(int j=0;j<Q;j++){memset(x.t.v,j,Q);x.k=NUM;x.sz=1;x.a=j;x.b=x.w=0;x.pos=l.used;l.put(x);}
  auto un=[&](const T1&g,int cost,int k,int w){for(int i=from(c-cost),I=c-cost>=1?to(c-cost):0;i<I;i++){if(!tick())return false;for(int q=0;q<Q;q++)x.t.v[q]=g.v[l.e[i].t.v[q]];x.k=k;x.w=w;x.a=i;x.b=-1;x.sz=l.e[i].sz+1;x.pos=l.used;l.put(x);}return true;};
  if(!un(phi,cf,PHI,0))return l;for(size_t w=0;w<L.one.size();w++)if(!un(L.one[w],cw,HLP,w))return l;
  for(int a=1;a<c;a++){int b=c-ca-a;if(b>=a)for(int i=from(a),I=to(a);i<I;i++)for(int j=a==b?i:from(b),J=to(b);j<J;j++){if(!tick())return l;for(int q=0;q<Q;q++){int s=l.e[i].t.v[q]+l.e[j].t.v[q];x.t.v[q]=s>=Q?s-Q:s;}x.k=ADD;x.w=0;x.a=i;x.b=j;x.sz=l.e[i].sz+l.e[j].sz+1;x.pos=l.used;l.put(x);}
   if(L.two.size()){b=c-cw-a;if(b>=1)for(size_t w=0;w<L.two.size();w++)for(int i=from(a),I=to(a);i<I;i++)for(int j=from(b),J=to(b);j<J;j++){if(!tick())return l;for(int q=0;q<Q;q++)x.t.v[q]=L.two[w][l.e[i].t.v[q]*Q+l.e[j].t.v[q]];x.k=HLP;x.w=100+w;x.a=i;x.b=j;x.sz=l.e[i].sz+l.e[j].sz+1;x.pos=l.used;l.put(x);}}}
  l.st.push_back(l.e.size());}
 return l;}
// ---- candidates
struct Cd{int ar;T1 o;T2 t;double util;int words;ull key;bool node;};
struct Former{const List&l;const T1&phi;int nodes;bool us;
 bool body(int r,int a,int b,T2&o,bool&sa,bool&sb,int&ops){nodes++;if(r==a){sa=true;for(int i=0;i<961;i++)o[i]=i/Q;return true;}if(r==b){sb=true;for(int i=0;i<961;i++)o[i]=i%Q;return true;}const E&e=l.e[r];if(e.k==U)return false;if(e.k==NUM){fill(o.begin(),o.end(),e.a);return true;}ops++;T2 p(961);if(!body(e.a,a,b,p,sa,sb,ops))return false;if(e.k==PHI){for(int i=0;i<961;i++)o[i]=phi.v[p[i]];return true;}T2 q(961);if(!body(e.b,a,b,q,sa,sb,ops))return false;for(int i=0;i<961;i++)o[i]=(p[i]+q[i])%Q;return true;}
 void sub(int r,set<int>&s){if(!s.insert(r).second)return;if(l.e[r].k==PHI)sub(l.e[r].a,s);if(l.e[r].k==ADD){sub(l.e[r].a,s);sub(l.e[r].b,s);}}};
vector<Cd> form(const List&l,const T1&phi,const vector<int>&ex,ll&billA,ll&billB){Former F{l,phi,0,false};map<ull,Cd>M;set<int>all;for(int t:ex)F.sub(t,all);unordered_set<ull>nt;for(int r:all)nt.insert(h1(l.e[r].t));
 for(int t:ex){set<int>S;F.sub(t,S);for(int r:S)if(l.e[r].sz>=4){set<int>D;F.sub(r,D);D.erase(r);vector<int>d(D.begin(),D.end());map<ull,double>best;
  for(size_t i=0;i<d.size();i++)for(int j=-1;j<(int)i;j++){int a=d[i],b=j<0?-1:d[j];double sv=l.e[r].sz-1-l.e[a].sz-(b<0?0:l.e[b].sz);if(sv<1)continue;billA+=31;T2 o(961);bool sa=false,sb=false;int ops=0;F.nodes=0;bool ok=F.body(r,a,b,o,sa,sb,ops)&&sa&&(b<0||sb);billB+=b<0?max(1,ops):31*max(1,ops);if(!ok)continue;
   int ar=b<0?1:2;Cd c;c.ar=ar;for(int x=0;x<Q;x++)c.o.v[x]=o[x*Q];if(ar==1?isline(c.o.v,1):flat2(o))continue;if(ar==2){T2 s(961);for(int x=0;x<Q;x++)for(int y=0;y<Q;y++)s[x*Q+y]=o[y*Q+x];if(s<o)o=s;}
   ull h=hsh(o,961)*5+ar;auto it=best.find(h);if(it==best.end()||it->second<sv)best[h]=sv;if(!M.count(h)){c.t=o;c.words=F.nodes;c.util=-F.nodes;c.key=h;c.node=ar==1&&nt.count(h1(c.o));M[h]=c;}else M[h].words=min(M[h].words,F.nodes);}
  for(auto&b:best)M[b.first].util+=b.second;}}
 vector<Cd>v;for(auto&m:M)v.push_back(m.second);sort(v.begin(),v.end(),[](const Cd&a,const Cd&b){return a.util!=b.util?a.util>b.util:a.key<b.key;});return v;}
Lang plus1(Lang L,const Cd&c){if(c.ar==1)L.one.push_back(c.o);else L.two.push_back(c.t);return L;}
struct Field{T1 phi,inv;T2 H;vector<T1>tr,te;vector<int>hr,he;int ord[Q];};
Field field(ull seed,int W){Rng r{mix(seed*7919+W)};Field f;do{for(int i=0;i<Q;i++)f.phi.v[i]=i;for(int i=Q-1;i>0;i--)swap(f.phi.v[i],f.phi.v[r.in(i+1)]);}while(isline(f.phi.v,1));for(int i=0;i<Q;i++)f.inv.v[f.phi.v[i]]=i;f.H.assign(961,0);
 if(W)while(true){Node b=gen(r,W,2,.6);for(int x=0;x<Q;x++)for(int y=0;y<Q;y++)f.H[x*Q+y]=eval(b,x,y,f.phi,f.H);if(count(b,PHI)>=2&&count(b,U)&&count(b,VY)&&!flat2(f.H))break;}
 vector<T1>seen;auto draw=[&](bool test,vector<T1>&o,vector<int>&h){while(true){bool uh=W&&r.in(2);Node e=uh?gen(r,(test?5:3)+r.in(3),1,.5):test?gen(r,8+r.in(7),0,.5):gen(r,4+r.in(5),0,.5);if(uh?!count(e,HLP):!count(e,PHI))continue;T1 t;for(int x=0;x<Q;x++)t.v[x]=eval(e,x,0,f.phi,f.H);if(isline(t.v,1)||find(seen.begin(),seen.end(),t)!=seen.end())continue;seen.push_back(t);o.push_back(t);h.push_back(count(e,HLP));return;}};
 for(int i=0;i<10;i++)draw(false,f.tr,f.hr);for(int i=0;i<20;i++)draw(true,f.te,f.he);for(int i=0;i<Q;i++)f.ord[i]=i;for(int i=Q-1;i>0;i--)swap(f.ord[i],f.ord[r.in(i+1)]);return f;}
double saved(const Lang&L,const T1&phi,ll c,const vector<T1>&T,const vector<double>&old,ll&u){List l=mk(L,phi,c);u+=l.used;double s=0;for(size_t i=0;i<T.size();i++){int k=l.find(T[i]);if(k>=0)s+=log2((old[i]+32)/(l.e[k].pos+32.));}return s;}
// backward search from the answers at the first K asked places. one node = one calculation. returns nodes used; sets ok
struct Sig{unordered_map<ull,int>m;int K;const int*o;ull key(const unsigned char*z)const{ull h=0;for(int i=0;i<K;i++)h=mix(h*37+z[i]+1);return h;}Sig(const vector<const List*>&ls,int K,const int*o):K(K),o(o){size_t n=0;for(auto l:ls)n+=l->e.size();m.reserve(n);for(size_t a=0;a<ls.size();a++)for(size_t i=0;i<ls[a]->e.size();i++){unsigned char z[Q];for(int q=0;q<K;q++)z[q]=ls[a]->e[i].t.v[o[q]];m.emplace(key(z),(int)(a*100000000+i));}}};
ll backward(const T1&X,const Field&f,const Sig&S,const List&l,const vector<const List*>&ls,int cf,int ca,ll M,bool&ok){struct N{unsigned char z[Q];int par;int by;bool add;};vector<vector<int>>B(200);vector<N>v;unordered_set<ull>seen;int K=S.K;ll used=0;ok=false;N r;for(int q=0;q<K;q++)r.z[q]=X.v[f.ord[q]];r.par=-1;r.by=-1;r.add=false;v.push_back(r);B[0].push_back(0);seen.insert(S.key(r.z));int wrong=0;
 auto test=[&](int id){auto it=S.m.find(S.key(v[id].z));if(it==S.m.end())return false;T1 t=ls[it->second/100000000]->e[it->second%100000000].t;for(int n=id;v[n].par>=0;n=v[n].par){if(v[n].by<0)for(int q=0;q<Q;q++)t.v[q]=f.phi.v[t.v[q]];else for(int q=0;q<Q;q++)t.v[q]=(t.v[q]+l.e[v[n].by].t.v[q])%Q;}if(t==X){ok=true;return true;}wrong++;return wrong>15;};
 if(test(0))return 0;for(int c=1;c<200;c++){if(c>=cf)for(int id:B[c-cf]){if(used>=M)return used;used++;N n;for(int q=0;q<K;q++)n.z[q]=f.inv.v[v[id].z[q]];n.par=id;n.by=-1;n.add=false;if(!seen.insert(S.key(n.z)).second)continue;v.push_back(n);B[c].push_back(v.size()-1);if(test(v.size()-1))return used;}
  for(int d=0;d<=c-ca-1;d++){int fc=c-ca-d;if(fc+1>=(int)l.st.size())continue;for(size_t z=0;z<B[d].size();z++){int id=B[d][z];if(v[id].add)continue;for(int i=l.st[fc];i<l.st[fc+1];i++){if(used>=M)return used;used++;N n;for(int q=0;q<K;q++)n.z[q]=(v[id].z[q]+Q-l.e[i].t.v[f.ord[q]])%Q;n.par=id;n.by=i;n.add=true;if(!seen.insert(S.key(n.z)).second)continue;v.push_back(n);B[c].push_back(v.size()-1);if(test(v.size()-1))return used;}}}}
 return used;}
int main(int ac,char**av){int W=atoi(av[1]);ll s0=atoll(av[2]);int nf=atoi(av[3]);string mode=av[4];const ll B=1000000,tri=3750;
 for(ll s=s0;s<s0+nf;s++){Field f=field(s,W);int nh=0;for(int h:f.he)nh+=h>0;
  auto say=[&](const string&n,const vector<const List*>&ls,ll used,const string&note=""){int ok=0,okh=0;for(size_t i=0;i<f.te.size();i++){bool y=false;for(auto l:ls)y|=l->find(f.te[i])>=0;ok+=y;okh+=y&&f.he[i];}printf("%d %lld %s %d %d %d %lld %s\n",W,s,n.c_str(),ok,okh,nh,used,note.c_str());};
  // two-end arm: list(s) already paid with 'used', rest of B is for backward nodes, the same share for each of the 20 functions
  auto both=[&](const string&n,const vector<const List*>&ls,const Price&p,double z,ll used,ll pool){Sig S(ls,12,f.ord);const List&l=*ls.back();int ok=0,okh=0,qs=0;ll u=used;ll left=pool;for(size_t i=0;i<f.te.size();i++){bool y=false;for(auto a:ls)y|=a->find(f.te[i])>=0;if(!y){ll M=left/(ll)(f.te.size()-i);ll g=backward(f.te[i],f,S,l,ls,bits2(p.f*z),bits2(p.p*z),M,y);u+=g;left-=g;qs+=y?12:31;}else qs+=6;ok+=y;okh+=y&&f.he[i];}printf("%d %lld %s %d %d %d %lld q %d\n",W,s,n.c_str(),ok,okh,nh,u,qs);};
  Lang P;
  if(mode=="grid"){for(double n:{.15,.25,.35,.45})for(double p:{.15,.2,.25,.3,.35})for(double u:{.15,.2,.25,.3}){double ph=1-n-p-u;if(ph<.09||ph>.46)continue;Lang L;L.p={u,n,p,ph};List l=mk(L,f.phi,B);char b[99];sprintf(b,"u%.2f_n%.2f_p%.2f_f%.2f",u,n,p,ph);say(b,{&l},l.used);}fflush(stdout);continue;}
  List pl=mk(P,f.phi,B);say("plain",{&pl},pl.used);
  if(mode=="mult"){for(int k:{2,3,4}){List l=mk(P,f.phi,k*B);say("plain_x"+to_string(k),{&l},l.used);}fflush(stdout);continue;}
  List E0=mk(P,f.phi,B*2/5);vector<int>ex;vector<double>old(10,E0.used);for(int i=0;i<10;i++){int k=E0.find(f.tr[i]);if(k>=0){ex.push_back(k);old[i]=E0.e[k].pos;}}
  auto learn=[&](const List&l,const vector<int>&t){double n[4]={1,1,1,1};function<void(int)>go=[&](int r){const E&e=l.e[r];n[e.k]++;if(e.k==ADD){go(e.a);go(e.b);}if(e.k==PHI)go(e.a);};for(int r:t)go(r);double z=n[0]+n[1]+n[2]+n[3];Price p;p.u=n[U]/z;p.n=n[NUM]/z;p.p=n[ADD]/z;p.f=n[PHI]/z;return p;};
  Lang O;O.p=learn(E0,ex);{List l=mk(O,f.phi,B-E0.used);say("order",{&E0,&l},E0.used+l.used);}
  {Lang L=O;L.two.push_back(f.H);if(W){List l=mk(L,f.phi,B-E0.used);say("told",{&E0,&l},E0.used+l.used);}}
  ll a=0,b=0;vector<Cd>C=form(E0,f.phi,ex,a,b);int n1=0,n1n=0;for(auto&c:C){n1+=c.ar==1;n1n+=c.node;}
  auto pick=[&](const Lang&base,ll&u,function<bool(const Cd&)>ok,double&bh,ll stop){int bi=-1;bh=-1e9;for(size_t i=0;i<C.size()&&u+tri<stop;i++)if(ok(C[i])){double h=saved(plus1(base,C[i]),f.phi,tri,f.tr,old,u);if(h>bh){bh=h;bi=i;}}return bi;};
  double bh;char nt[200];auto any=[](const Cd&){return true;};auto one=[](const Cd&c){return c.ar==1;};auto node=[](const Cd&c){return c.node;};
  auto arm=[&](const string&n,const Lang&base,ll bill,function<bool(const Cd&)>ok){ll u=E0.used+bill;int i=pick(base,u,ok,bh,B*3/5);List l=mk(i<0?base:plus1(base,C[i]),f.phi,B-u);sprintf(nt,"arity %d node %d bits %.1f cands %zu one %d node1 %d billA %lld billB %lld",i<0?0:C[i].ar,i<0?0:(int)C[i].node,bh,C.size(),n1,n1n,a,b);say(n,{&E0,&l},u+l.used,nt);return i;};
  arm("effect",O,a,any);arm("effect_part",O,a,one);
  if(mode=="hind"){ // choose the candidate on 10 test functions, score on the other 10, both ways round
   ll u0=E0.used+a;int bi=pick(O,u0,any,bh,B*3/5);T2 hs(961);for(int x=0;x<Q;x++)for(int y=0;y<Q;y++)hs[x*Q+y]=f.H[y*Q+x];bool in=false;
   vector<array<int,2>>g;for(auto&c:C){in|=c.ar==2&&(c.t==f.H||c.t==hs);List l=mk(plus1(O,c),f.phi,B-E0.used-a);array<int,2>z{0,0};for(int i=0;i<20;i++)z[i%2]+=E0.find(f.te[i])>=0||l.find(f.te[i])>=0;g.push_back(z);}
   if(C.empty())continue;int b0=0,b1=0,bb=0;for(size_t i=0;i<g.size();i++){if(g[i][0]>g[b0][0])b0=i;if(g[i][1]>g[b1][1])b1=i;if(g[i][0]+g[i][1]>g[bb][0]+g[bb][1])bb=i;}
   printf("%d %lld hind %d %d %d 0 split %d in %d words_chosen %d\n",W,s,g[bb][0]+g[bb][1],g[bi][0]+g[bi][1],nh,g[b0][1]+g[b1][0],(int)in,C[bi].words);fflush(stdout);continue;}
  if(mode=="main"){arm("effect_fullbill",O,b,any);arm("effect_reuse",O,a,node);
   {ll u=E0.used+a;Lang L=O;double bb=-1e9;for(int r=0;r<3;r++){ll stop=E0.used+a+(B*3/5-E0.used-a)*(r+1)/3;int i=pick(L,u,one,bh,stop);if(i<0||bh<=bb)break;bb=bh;L=plus1(L,C[i]);}List l=mk(L,f.phi,B-u);say("parts3",{&E0,&l},u+l.used,to_string(L.one.size()));}
   // effect with the untouched prices; learned order from a small first list
   arm("effect_plainprice",P,a,any);
   {List S=mk(P,f.phi,B/10);vector<int>e2;for(auto&t:f.tr){int k=S.find(t);if(k>=0)e2.push_back(k);}Lang L;L.p=learn(S,e2);List l=mk(L,f.phi,B-S.used);say("order_small",{&S,&l},S.used+l.used);}
   if(ac>8){Lang L;L.p={atof(av[5]),atof(av[6]),atof(av[7]),atof(av[8])};List l=mk(L,f.phi,B);say("plain_tuned",{&l},l.used);}}
  if(mode=="main"||mode=="ends"){for(int sh:{2,4}){ll pool=B*sh/10;List l=mk(P,f.phi,B-pool);both("ends"+to_string(sh),{&l},P.p,1,l.used,pool);}
   for(int sh:{2,4}){ll pool=B*sh/10;ll u=E0.used+a;int i=pick(O,u,any,bh,B*3/5);if(B-u-pool<50000)pool=B-u-50000;List l=mk(i<0?O:plus1(O,C[i]),f.phi,B-u-pool);both("effect_ends"+to_string(sh),{&E0,&l},O.p,i<0?1:.8,u+l.used,pool);}}
  fflush(stdout);}}
