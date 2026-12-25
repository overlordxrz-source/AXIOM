// PAIRS: how many loops need TWO extra running values ("companions") before two pieces of a list can be joined?  Design: research/preregistrations/PAIRS1.md
//   ./pairs FAMILY control            controls only
//   ./pairs FAMILY gen                lists the loops and the companions, near copies among the companions, loops left out because their values explode.  No labels
//   ./pairs FAMILY count PART PARTS   labels every loop number i with i % PARTS == PART
//   optional last arguments: MIN (shortest piece, default 3) and BASE (longest piece compared exactly)
// "Enough": the values (answer, companions) of the two pieces decide the values of the whole. Tested so: if two pieces carry equal values, they must still do so after the same further piece is put
// behind both or in front of both. PIECES HAVE AT LEAST MIN ITEMS: shorter ones can simply be read again while joining, and a flag "is it empty / one item long?" would otherwise count as a companion.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <random>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std; typedef int64_t ll; typedef __int128 LL; typedef mt19937_64 R;
enum{ADD,MAX,MIN,ELS,MUL,EQ}; static const char*ON[]={"add","max","min","els","mul","eq"};
const ll NO=-(1LL<<62); const ll BIG=1000000; const double DNO=-1e305;
// the six words; "none" is ignored by max, min, els and passed on by add, mul.  T = __int128 (exact) or double (only for the test of growth)
template<class T>static inline T ap(int o,T a,T b,T no){switch(o){case ADD:return a==no||b==no?no:a+b;case MAX:return a==no?b:b==no?a:a>b?a:b;case MIN:return a==no?b:b==no?a:a<b?a:b;case ELS:return a==no?b:a;case MUL:return a==no||b==no?no:a*b;default:return a==b;}}
struct E{int8_t n,o1,o2,l1,l2,l3,side;};
template<class T>static inline T ev(const E&e,const T*L,T no){if(!e.n)return L[(int)e.l1];if(e.n==1)return ap<T>(e.o1,L[(int)e.l1],L[(int)e.l2],no);T z=ap<T>(e.o2,L[(int)e.l1],L[(int)e.l2],no);return e.side?ap<T>(e.o1,L[(int)e.l3],z,no):ap<T>(e.o1,z,L[(int)e.l3],no);}
static string sh(const E&e){static const char*N[]={"v","x","0","1","none","h"};auto z=[&](int o,string a,string b){return string(ON[o])+"("+a+","+b+")";};if(!e.n)return N[(int)e.l1];if(e.n==1)return z(e.o1,N[(int)e.l1],N[(int)e.l2]);string y=z(e.o2,N[(int)e.l1],N[(int)e.l2]);return e.side?z(e.o1,N[(int)e.l3],y):z(e.o1,y,N[(int)e.l3]);}
static vector<E> exprs(int leaves,const vector<int>&ops){vector<E>v;for(int i=0;i<leaves;i++)v.push_back({0,0,0,(int8_t)i,0,0,0});for(int o:ops)for(int a=0;a<leaves;a++)for(int b=0;b<leaves;b++)v.push_back({1,(int8_t)o,0,(int8_t)a,(int8_t)b,0,0});
 for(int o:ops)for(int p:ops)for(int a=0;a<leaves;a++)for(int b=0;b<leaves;b++)for(int c=0;c<leaves;c++)for(int s=0;s<2;s++)v.push_back({2,(int8_t)o,(int8_t)p,(int8_t)a,(int8_t)b,(int8_t)c,(int8_t)s});return v;}
struct Loop{E e;ll init;int h;E he;ll hi;string s()const{auto c=[](ll z){return z==NO?string("none"):to_string(z);};return (h>=0?"h="+c(hi)+"; h<-"+[&]{string q=sh(he);for(char&ch:q)if(ch=='v')ch='h';return q;}()+" | ":"")+"v="+c(init)+"; v<-"+sh(e);}};
struct Fam{const char*n;vector<int>ops;vector<ll>A;int gen,base,m;}; // gen: loops count as different if they differ on lists up to this length; base: pieces up to this length are compared exactly
typedef vector<ll> Beh; typedef vector<int> Id;
static Id names(const Beh&b,size_t from=0){unordered_map<ll,int>m;m.reserve(1024);Id r(b.size(),-1);for(size_t i=from;i<b.size();i++)r[i]=m.emplace(b[i],(int)m.size()).first->second;return r;}
static uint64_t hs(const Id&b,size_t from,size_t to){uint64_t h=1469598103934665603ull;for(size_t i=from;i<to;i++){h^=(uint32_t)b[i];h*=1099511628211ull;h^=h>>29;}return h;}
int main(int c,char**v){
 vector<Fam>F={{"dev",{ADD,MUL,MAX,EQ},{0,1},8,8,3},{"wide",{ADD,MAX,MIN,ELS,MUL,EQ},{-1,0,1,2},6,5,3}};Fam f=F[!strcmp(v[1],"wide")];string mode=v[2];if(!strcmp(v[1],"wide")&&mode!="gen"&&mode!="control"){fprintf(stderr,"refused: the wide family must not be labelled\n");return 9;}int part=c>4?atoi(v[3]):0,parts=c>4?atoi(v[4]):1;if(c>5)f.m=atoi(v[5]);if(c>6)f.base=atoi(v[6]);const int MI=f.m,TOP=f.base+f.m;const int K=f.A.size();R r(20261225);
 // all lists up to base+1, a list after its beginnings
 vector<int>st={0,1};{int q=1;for(int d=1;d<=TOP;d++){q*=K;st.push_back(st.back()+q);}}const int S=st[TOP+1],U=st[f.base+1],G=st[f.gen+1],U0=st[MI];vector<int>par(S,-1),len(S,0),sy(S,0);for(int d=1;d<=TOP;d++)for(int i=st[d];i<st[d+1];i++){int q=i-st[d];par[i]=st[d-1]+q/K;sy[i]=q%K;len[i]=d;}
 int KM=1;for(int z=0;z<MI;z++)KM*=K;const int X=2*KM,XR=4,XL=2*XR;auto ext=[&](int u,int e){int d=len[u],q=u-st[d];if(e<KM)return st[d+MI]+q*KM+e;int p=1;for(int z=0;z<d;z++)p*=K;return st[d+MI]+(e-KM)*p+q;}; vector<int>xt((size_t)U*X);for(int u=U0;u<U;u++)for(int e=0;e<X;e++)xt[(size_t)u*X+e]=ext(u,e);
 // long lists: N pieces of 8 to 40 items (each with a shuffled and a neighbour-swapped copy), then the same with one of 4 short pieces of MIN to MIN+2 items behind, or one of 4 in front.  Row t = piece t%N in version t/N (0 itself, 1..4 behind, 5..8 in front)
 const int N=7500;vector<vector<int8_t>>W;{for(int i=0;i<N/3;i++){int n=8+r()%33,kind=r()%4;vector<int8_t>w(n);int m=r()%K,m2=r()%K;for(auto&z:w)z=kind==0?r()%K:kind==1?(r()%5?m:r()%K):kind==2?(r()%2?m:m2):(r()%8?(r()%2?m:m2):r()%K);auto s=w;shuffle(s.begin(),s.end(),r);auto t=w;int q=r()%(n-1);swap(t[q],t[q+1]);W.push_back(w);W.push_back(s);W.push_back(t);}}
 vector<vector<int8_t>>EX;for(int e=0;e<XL;e++){vector<int8_t>w(MI+min(e%XR,2));for(auto&z:w)z=r()%K;EX.push_back(w);}for(int e=0;e<XL;e++)for(int i=0;i<N;i++){auto w=W[i];w.insert(e<XR?w.end():w.begin(),EX[e].begin(),EX[e].end());W.push_back(w);}
 // ---- running a loop ----
 auto step=[&](const Loop&p,LL&a,LL&h,ll x){LL L[6]={a,x,0,1,NO,h};LL z=ev<LL>(p.e,L,NO);if(p.h>=0){LL M[6]={h,x,0,1,NO,0};h=ev<LL>(p.he,M,NO);}a=z;};
 const LL CAP=(LL)1000000000000LL;
 auto onAll=[&](const Loop&p,Beh&b,int upto,ll cap){static vector<LL>A,H;A.resize(S);H.resize(S);b.resize(upto);A[0]=p.init;H[0]=p.h>=0?p.hi:0;b[0]=p.init;for(int i=1;i<upto;i++){LL a=A[par[i]],h=H[par[i]];step(p,a,h,f.A[sy[i]]);if(a!=NO&&(a>cap||a<-(LL)cap))return false;A[i]=a;H[i]=h;b[i]=(ll)a;}return true;};
 auto onLong=[&](const Loop&p,Beh&b){b.resize(W.size());for(size_t i=0;i<W.size();i++){if(i>=(size_t)N&&i<(size_t)N*(XR+1)){continue;}LL a=p.init,h=p.h>=0?p.hi:0;for(auto z:W[i]){step(p,a,h,f.A[z]);if(a!=NO&&(a>CAP||a<-CAP))return false;}if(a!=NO&&(a>CAP||a<-CAP))return false;b[i]=(ll)a;if(i<(size_t)N)for(int e=0;e<XR;e++){LL a2=a,h2=h;for(auto z:EX[e]){step(p,a2,h2,f.A[z]);if(a2!=NO&&(a2>CAP||a2<-CAP))return false;}if(a2!=NO&&(a2>CAP||a2<-CAP))return false;b[(size_t)N*(e+1)+i]=(ll)a2;}}return true;};
 // does the answer of a loop grow like a power (the whole list packed into one number)?  Lists of 256 items: every pattern of period 1 to 4 and 200 random ones; more than 10^12 = grows
 vector<vector<int8_t>>P;for(int per=1;per<=4;per++){int q=1;for(int z=0;z<per;z++)q*=K;for(int i=0;i<q;i++){vector<int8_t>w(256);int t=i;vector<int>d;for(int z=0;z<per;z++){d.push_back(t%K);t/=K;}for(int z=0;z<256;z++)w[z]=d[z%per];P.push_back(w);}}for(int i=0;i<200;i++){vector<int8_t>w(256);for(auto&z:w)z=r()%K;P.push_back(w);}
 auto grows=[&](const Loop&p){auto D=[](ll z){return z==NO?DNO:(double)z;};for(auto&w:P){double a=D(p.init),h=p.h>=0?D(p.hi):0;for(auto z:w){double L[6]={a,(double)f.A[z],0,1,DNO,h},M[6]={h,(double)f.A[z],0,1,DNO,0};a=ev<double>(p.e,L,DNO);if(p.h>=0)h=ev<double>(p.he,M,DNO);if(a!=DNO&&fabs(a)>1e12)return true;}}return false;};
 // companions: exact set of reachable values after 64 and 128 items; allowed if never beyond 4 * largest item * number of items
 ll mxA=0;for(ll a:f.A)mxA=max(mxA,llabs(a));auto reach=[&](const Loop&p,int n)->double{unordered_set<ll>s={p.init};double big=0;for(int i=0;i<n;i++){unordered_set<ll>t;for(ll a:s)for(ll x:f.A){LL q=a,h=0;step(p,q,h,x);if(q!=NO){double z=fabs((double)q);if(z>1e9)return z;big=max(big,z);}t.insert((ll)q);}s=t;if(s.size()>200000)return 1e9;}return big;};
 const ll I0[3]={0,1,NO};vector<Loop>comp,help;vector<Beh>helpB;unordered_set<uint64_t>one,cs;double hiOk=0,loBad=1e300;int packed=0;Beh b;auto idh=[&](const Beh&q){uint64_t h=1469598103934665603ull;for(ll z:q){h^=(uint64_t)z;h*=1099511628211ull;h^=h>>29;}return h;};
 vector<Id>ci,cl;for(auto&e:exprs(5,f.ops))for(ll i:I0){Loop p{e,i,-1,{},0};if(onAll(p,b,G,BIG)&&one.insert(idh(b)).second&&e.n<2)help.push_back(p);double g=reach(p,64);if(g>4*mxA*64||reach(p,128)>4*mxA*128){loBad=min(loBad,g);packed++;continue;}hiOk=max(hiOk,g);onAll(p,b,S,(ll)1e15);Id q=names(b,U0);if(*max_element(q.begin(),q.end())<=0)continue;if(!cs.insert(hs(q,U0,S)).second)continue;comp.push_back(p);ci.push_back(q);onLong(p,b);cl.push_back(names(b));}
 const int C=comp.size();printf("family %s: lists %d, pieces compared exactly %d (%d to %d items), long pieces %d | companions allowed %d (largest value after 64 items %.0f), left out because they grow %d (smallest %.3g) | pairs %d\n",f.n,S-1,U-U0,MI,f.base,N,C,hiOk,packed,loBad,C*(C-1)/2);fflush(stdout);
 const int B=(C+63)/64;typedef vector<uint64_t> M;vector<int>row((size_t)U*C);for(int a=0;a<C;a++)for(int u=U0;u<U;u++)row[(size_t)u*C+a]=ci[a][u];vector<int>rowL((size_t)N*C);for(int a=0;a<C;a++)for(int u=0;u<N;u++)rowL[(size_t)u*C+a]=cl[a][u];
 auto mask=[&](const int*x,const int*y,M&m){m.assign(B,0);for(int a=0;a<C;a++)if(x[a]!=y[a])m[a>>6]|=1ull<<(a&63);};
 // a view: ids on base pieces and on their extensions; two views (all short pieces; long pieces)
 struct View{int n,X;function<int(int,int)>at;}; 
 struct Tab{vector<uint64_t>k;vector<int>r;vector<uint32_t>g;uint32_t t=0;Tab(){k.resize(1<<16);r.resize(1<<16);g.assign(1<<16,0);}int put(uint64_t x,int u){uint32_t q=(x*0x9E3779B97F4A7C15ull)>>48;while(g[q]==t){if(k[q]==x)return r[q];q=(q+1)&65535;}g[q]=t;k[q]=x;r[q]=u;return u;}}T;
 // first conflict of a set of values Z (1 to 3 of them): pieces u,w with equal values and an extension after which value number z differs.  Returns false if there is none
 auto conflict=[&](const vector<const int*>&Z,bool lg,int&u1,int&u2,int&z1,int&dist)->bool{T.t++;dist=0;int m=Z.size();if(!lg){for(int u=U0;u<U;u++){uint64_t k=0;for(auto z:Z)k=k<<21|(uint32_t)z[u];int w=T.put(k,u);if(w==u){dist++;continue;}const int*a=&xt[(size_t)u*X],*b=&xt[(size_t)w*X];for(int e=0;e<X;e++)for(int z=0;z<m;z++)if(Z[z][a[e]]!=Z[z][b[e]]){u1=u;u2=w;z1=z;return true;}}return false;}
  for(int u=0;u<N;u++){uint64_t k=0;for(auto z:Z)k=k<<21|(uint32_t)z[u];int w=T.put(k,u);if(w==u){dist++;continue;}for(int e=1;e<=XL;e++)for(int z=0;z<m;z++)if(Z[z][(size_t)N*e+u]!=Z[z][(size_t)N*e+w]){u1=u;u2=w;z1=z;return true;}}return false;};
 // own conflicts of every companion, kept as (u,w): used to rule pairs out quickly
 vector<vector<pair<int,int>>>own(C);vector<M>dummy;for(int a=0;a<C;a++){unordered_map<int,int>rep;for(int u=U0;u<U&&own[a].size()<200;u++){int w=rep.emplace(ci[a][u],u).first->second;if(w==u)continue;for(int e=0;e<X;e++)if(ci[a][xt[(size_t)u*X+e]]!=ci[a][xt[(size_t)w*X+e]]){own[a].push_back({u,w});if(r()%3==0)rep[ci[a][u]]=u;break;}}}
 struct Res{int label;vector<int>one;vector<pair<int,int>>two;int maxdist,fellLong,minColl;}; // label 0 nothing, 1 one, 2 pair, 3 no listed pair, 4 grows
 auto judge=[&](const Id&p,const Id&pl,bool wantPairs,int ma=-1,int mb=-1)->Res{Res q{3,{},{},0,0,1<<30};int u,w,z,d;bool lg;const int*P0=p.data(),*P1=pl.data();if(!conflict({P0},0,u,w,z,d)&&!conflict({P1},1,u,w,z,d)){q.label=0;return q;}
  vector<M>al(C,M(B,~0ull));M sg(B,~0ull);M m;auto useP=[&](const M&m){for(int i=0;i<B;i++)sg[i]&=m[i];for(int a=0;a<C;a++)if(!(m[a>>6]>>(a&63)&1))for(int i=0;i<B;i++)al[a][i]&=m[i];};
  {unordered_map<int,int>rep;int k=0;for(int u=U0;u<U&&k<400;u++){int w=rep.emplace(p[u],u).first->second;if(w==u)continue;for(int e=0;e<X;e++)if(p[xt[(size_t)u*X+e]]!=p[xt[(size_t)w*X+e]]){mask(&row[(size_t)u*C],&row[(size_t)w*C],m);useP(m);k++;if(k%3==0)rep[p[u]]=u;break;}}}
  auto pull=[&](int u,int w,bool lg){mask(lg?&rowL[(size_t)u*C]:&row[(size_t)u*C],lg?&rowL[(size_t)w*C]:&row[(size_t)w*C],m);};
  for(int a=0;a<C;a++)if(sg[a>>6]>>(a&63)&1){bool ok=true;for(int s=0;s<2&&ok;s++)if(conflict(s?vector<const int*>{P1,cl[a].data()}:vector<const int*>{P0,ci[a].data()},s,u,w,z,d))ok=false;if(ok)q.one.push_back(a);}
  if(q.one.size()){q.label=1;if(!wantPairs)return q;}
  for(int a=0;a<C;a++)for(auto&o:own[a])if(p[o.first]==p[o.second]){pull(o.first,o.second,0);for(int i=0;i<B;i++)al[a][i]&=m[i];}
  for(int a=0;a<C;a++)for(int b=a+1;b<C;b++){if(ma>=0&&(a!=ma||b!=mb))continue;if(!(al[a][b>>6]>>(b&63)&1)||!(al[b][a>>6]>>(a&63)&1))continue;bool ok=true;int d0=0,d1=0;for(int s=0;s<2&&ok;s++){lg=s;if(conflict(s?vector<const int*>{P1,cl[a].data(),cl[b].data()}:vector<const int*>{P0,ci[a].data(),ci[b].data()},lg,u,w,z,s?d1:d0)){ok=false;if(s)q.fellLong++;pull(u,w,lg);if(z==0)useP(m);else{int t=z==1?a:b;for(int i=0;i<B;i++)al[t][i]&=m[i];}}}
   if(ok){q.two.push_back({a,b});q.maxdist=max(q.maxdist,d0);q.minColl=min(q.minColl,N-d1);}}
  if(q.label!=1&&q.two.size())q.label=2;return q;};
 if(mode!="gen"&&mode!="count"&&mode!="control"){fprintf(stderr,"unknown mode\n");return 2;} if(mode=="control"){int bad=0; // growth: these must be refused or let through
  auto G1=[&](const char*n,Loop p,bool one,bool want){bool g=one?reach(p,64)>4*mxA*64:grows(p);printf("%-46s wanted %-12s got %-12s %s\n",n,want?"grows":"fine",g?"grows":"fine",g==want?"ok":"WRONG");bad+=g!=want;};E dbl{2,ADD,ADD,0,0,1,0},su{1,ADD,0,0,1,0,0},sq{2,ADD,MUL,5,5,0,0},hx{1,ADD,0,5,1,0,0},pr{1,MUL,0,0,1,0,0};
  G1("companion v<-2v+x (packs the list)",{dbl,0,-1,{},0},true,true);G1("companion v<-v+x",{su,0,-1,{},0},true,false);G1("answer v<-2v+x",{dbl,0,-1,{},0},false,true);G1("answer v<-v+x",{su,0,-1,{},0},false,false);G1("answer v<-v+h*h, h<-h+x",{sq,0,0,su,0},false,false);G1("answer v<-h+x, h<-h*x from 1",{hx,0,0,pr,1},false,K!=2); // hand-made answers: any function of a list; values on all short and on all long lists
  auto lists=[&](function<ll(const vector<ll>&)>g,Id&p,Id&pl){Beh b(S),bl(W.size());vector<vector<ll>>w(S);for(int i=0;i<S;i++){if(i){w[i]=w[par[i]];w[i].push_back(f.A[sy[i]]);}b[i]=g(w[i]);}for(size_t i=0;i<W.size();i++){vector<ll>q;for(auto z:W[i])q.push_back(f.A[z]);bl[i]=g(q);}p=names(b,U0);pl=names(bl);};
  const char*LN[]={"nothing","one","pair","not solvable"};auto show=[&](const char*n,int want,function<ll(const vector<ll>&)>g){Id p,pl;lists(g,p,pl);Res q=judge(p,pl,false);printf("%-46s wanted %-12s got %-12s %s  singles %zu pairs %zu%s%s\n",n,LN[want],LN[q.label],want==q.label?"ok":"WRONG",q.one.size(),q.two.size(),q.two.size()?" e.g. ":"",q.two.size()?(comp[q.two[0].first].s()+"  WITH  "+comp[q.two[0].second].s()).c_str():"");fflush(stdout);return want==q.label;};
  auto sum=[](const vector<ll>&w){ll s=0;for(ll x:w)s+=x;return s;};
  bad+=!show("sum",0,sum);bad+=!show("largest item",0,[](const vector<ll>&w){return w.size()?*max_element(w.begin(),w.end()):NO;});bad+=!show("best sum of a beginning",K==2?0:1,[](const vector<ll>&w){ll s=0,m=0;for(ll x:w){s+=x;m=max(m,s);}return m;});
  bad+=!show("is the last item equal to the first?",K==2?1:2,[](const vector<ll>&w){return w.size()?(ll)(w.front()==w.back()):0;});
  bad+=!show("is twice the sum equal to the length?",2,[&](const vector<ll>&w){ll s=0;for(ll x:w)s+=x;return (ll)(2*s==(ll)w.size());});
  bad+=!show("second item from the end",MI>=2?0:K==2?2:2,[](const vector<ll>&w){return w.size()>1?w[w.size()-2]:NO;});
  bad+=!show("largest = smallest?",1,[](const vector<ll>&w){return w.size()?(ll)(*max_element(w.begin(),w.end())==*min_element(w.begin(),w.end())):0;});
  bad+=!show("largest + smallest = 1?",K==2?1:2,[](const vector<ll>&w){return w.size()?(ll)(*max_element(w.begin(),w.end())+*min_element(w.begin(),w.end())==1):0;});
  for(int k=0;k<20;k++)bad+=!show("bit drawn from the whole list",3,[&](const vector<ll>&w){uint64_t h=k*7919+1;for(ll x:w){h^=(uint64_t)(x+17);h*=1099511628211ull;h^=h>>31;}return (ll)(h>>40&1);});
  // planted: an answer made from the values of two companions that are each complete by themselves: that very pair must be found
  vector<int>cl0;for(int a=0;a<C;a++){int u,w,z,d;if(!conflict({ci[a].data()},0,u,w,z,d)&&!conflict({cl[a].data()},1,u,w,z,d))cl0.push_back(a);}printf("companions complete by themselves: %zu of %d\n",cl0.size(),C);int miss=0,tried=0,lab[5]={0};
  for(int k=0;k<200&&cl0.size()>1;k++){int a=cl0[r()%cl0.size()],b=cl0[r()%cl0.size()];if(a==b)continue;if(a>b)swap(a,b);tried++;ll m1=1+r()%5,m2=1+r()%5,md=2+r()%2;Id p(S,-1),pl(W.size());for(int i=1;i<S;i++)p[i]=(ci[a][i]*m1+ci[b][i]*m2+(ll)ci[a][i]*ci[b][i])%md;for(size_t i=0;i<W.size();i++)pl[i]=0;
   // the names of values differ between short and long lists, so the planted answer is computed from the real values
   Beh va,vb,la,lb;onAll(comp[a],va,S,(ll)1e15);onAll(comp[b],vb,S,(ll)1e15);onLong(comp[a],la);onLong(comp[b],lb);auto g=[&](ll x,ll y){x=x==NO?-9:x;y=y==NO?-9:y;ll z=(x*m1+y*m2+x*y)%md;return (int)(z<0?z+md:z);};for(int i=1;i<S;i++)p[i]=g(va[i],vb[i]);for(size_t i=0;i<W.size();i++)pl[i]=g(la[i],lb[i]);
   Res q=judge(p,pl,true,a,b);lab[q.label]++;if(q.label!=0&&find(q.two.begin(),q.two.end(),make_pair(a,b))==q.two.end())miss++;}
  printf("planted pairs %d: missed %d | labels nothing %d one %d pair %d not solvable %d\n",tried,miss,lab[0],lab[1],lab[2],lab[3]);bad+=miss+lab[3];
  // the short way against trying every pair one by one: the full list of valid pairs must be the same.  Hand-made and planted answers only (in the development family also loops of the family)
  int cmp=0,dif=0,most=0;auto both=[&](const Id&q,const Id&ql){Res z=judge(q,ql,true);if(z.label==0)return;cmp++;vector<pair<int,int>>n;int u,w,t,d;for(int a=0;a<C;a++)for(int b2=a+1;b2<C;b2++)if(!conflict({q.data(),ci[a].data(),ci[b2].data()},0,u,w,t,d)&&!conflict({ql.data(),cl[a].data(),cl[b2].data()},1,u,w,t,d))n.push_back({a,b2});dif+=n!=z.two;most=max(most,(int)n.size());};
  if(f.gen!=6)for(int k=0;k<4000&&cmp<25;k++){auto ex=exprs(6,f.ops);Loop p{ex[r()%ex.size()],I0[r()%3],0,help[r()%help.size()].e,0};if(!onAll(p,b,S,(ll)1e12)||grows(p))continue;Beh bl;Id q=names(b,U0);if(!onLong(p,bl))continue;both(q,names(bl));}
  {Id p,pl;lists([](const vector<ll>&w){return w.size()?(ll)(w.front()==w.back()):0;},p,pl);both(p,pl);lists([](const vector<ll>&w){ll s=0;for(ll x:w)s+=x;return (ll)(2*s==(ll)w.size());},p,pl);both(p,pl);lists([](const vector<ll>&w){return w.size()?(ll)(*max_element(w.begin(),w.end())+*min_element(w.begin(),w.end())==1):0;},p,pl);both(p,pl);lists([](const vector<ll>&w){ll s=0,m=0;for(ll x:w){s+=x;m=max(m,s);}return m;},p,pl);both(p,pl);
   for(int k=0;k<24;k++){int a=r()%C,c2=r()%C;if(a==c2)continue;ll m1=1+r()%5,m2=1+r()%5,md=2+r()%2;Beh va,vb,la,lb;onAll(comp[a],va,S,(ll)1e15);onAll(comp[c2],vb,S,(ll)1e15);onLong(comp[a],la);onLong(comp[c2],lb);auto g=[&](ll x,ll y){x=x==NO?-9:x;y=y==NO?-9:y;ll z=(x*m1+y*m2+x*y)%md;return (int)(z<0?z+md:z);};Id q(S,-1),ql(W.size());for(int i=U0;i<S;i++)q[i]=g(va[i],vb[i]);for(size_t i=0;i<W.size();i++)ql[i]=g(la[i],lb[i]);both(q,ql);}}
  printf("short way against trying all %d pairs one by one: %d answers compared, longest list of valid pairs %d, different %d\n",C*(C-1)/2,cmp,most,dif);bad+=dif+(cmp<10);printf("%s\n",bad?"CONTROLS FAILED":"all controls passed");return bad!=0;}
 // ---- the loops: answers with a helper, different from every one-value loop and from each other on lists up to gen items (the reviewed list); then those that agree on all lists of at least MIN items are merged ----
 vector<Loop>Q;unordered_set<uint64_t>fs,fn,ex1,ex2;ll tried=0,old=0,exT=0,exSlow=0;
 // explode: a value passes 10^6 on a list of up to gen items.  Such loops are never labelled; they are counted (told apart by their answers in double numbers, so "about") and tested for growth
 auto explode=[&](const Loop&p){exT++;static vector<double>A,H;A.resize(G);H.resize(G);auto D=[](ll z){return z==NO?DNO:(double)z;};A[0]=D(p.init);H[0]=D(p.hi);uint64_t h=1469598103934665603ull;unordered_map<uint64_t,int>nm;for(int i=1;i<G;i++){double a=A[par[i]],q=H[par[i]],x=(double)f.A[sy[i]];double L[6]={a,x,0,1,DNO,q},M[6]={q,x,0,1,DNO,0};A[i]=ev<double>(p.e,L,DNO);H[i]=ev<double>(p.he,M,DNO);if(i<U0)continue;uint64_t w;double z=A[i]==0?0:A[i];memcpy(&w,&z,8);h^=(uint32_t)nm.emplace(w,(int)nm.size()).first->second;h*=1099511628211ull;h^=h>>29;}if(ex1.insert(h).second&&!grows(p)){exSlow++;printf("explodes on short lists but does not grow: %s\n",p.s().c_str());}};for(auto&h:help){for(auto&e:exprs(6,f.ops)){if(!((e.l1==5)||(e.n>=1&&e.l2==5)||(e.n==2&&e.l3==5))||e.n==0)continue;for(ll i:I0){tried++;Loop p{e,i,0,h.e,h.init};if(!onAll(p,b,G,BIG)){if(mode=="gen")explode(p);continue;}if(one.count(idh(b)))continue;Id q=names(b);if(!fs.insert(hs(q,0,G)).second)continue;old++;q=names(b,U0);if(*max_element(q.begin(),q.end())<=0)continue;if(!fn.insert(hs(q,U0,G)).second)continue;Q.push_back(p);}}}
 printf("loops tried %lld, different (old list, the empty list counted) %lld, different on lists of at least %d items %zu\n",(long long)tried,(long long)old,MI,Q.size());fflush(stdout);
 if(mode=="gen"){ // companions only.  joint: do two pairs say the same about a list?  told[a][b]: on how many of all lists of MIN to TOP items does the best guess from the value of a hit the value of b?
  vector<int>nv(C);for(int a=0;a<C;a++)nv[a]=1+*max_element(ci[a].begin()+U0,ci[a].end());const int n=S-U0;unordered_set<uint64_t>js;vector<int>id,num,stamp;int t=0;vector<vector<double>>told(C,vector<double>(C,1));
  for(int a=0;a<C;a++)for(int b2=a+1;b2<C;b2++){size_t z=(size_t)nv[a]*nv[b2];if(id.size()<z){id.resize(z);num.resize(z);stamp.resize(z,0);}t++;int k=0;vector<int>ma(nv[a],0),mb(nv[b2],0);uint64_t h=1469598103934665603ull;for(int i=U0;i<S;i++){int x=ci[a][i],y=ci[b2][i];size_t q=(size_t)x*nv[b2]+y;if(stamp[q]!=t){stamp[q]=t;id[q]=k++;num[q]=0;}num[q]++;ma[x]=max(ma[x],num[q]);mb[y]=max(mb[y],num[q]);h^=(uint32_t)id[q];h*=1099511628211ull;h^=h>>29;}js.insert(h);ll sa=0,sb=0;for(int m:ma)sa+=m;for(int m:mb)sb+=m;told[a][b2]=(double)sa/n;told[b2][a]=(double)sb/n;}
  printf("pairs that differ as information %zu of %d\n",js.size(),C*(C-1)/2);
  printf("explode %zu different loops (about; of %lld tried) pass 10^6 on a list of up to %d items and get no label | of them not growing like a power %lld\n",ex1.size(),(long long)exT,f.gen,(long long)exSlow);
  // near copies: each tells the other on at least 99% of all lists.  Chains of near copies form one group
  vector<int>g(C);for(int a=0;a<C;a++)g[a]=a;function<int(int)>top=[&](int a){return g[a]==a?a:g[a]=top(g[a]);};int close=0;for(int a=0;a<C;a++)for(int b2=a+1;b2<C;b2++)if(told[a][b2]>=.99&&told[b2][a]>=.99){close++;g[max(top(a),top(b2))]=min(top(a),top(b2));}set<int>gs;for(int a=0;a<C;a++)gs.insert(top(a));
  printf("near copies %d pairs of companions, groups %zu of %d\n",close,gs.size(),C);for(int a=0;a<C;a++)printf("G %d %d %s\n",a,top(a),comp[a].s().c_str());puts("finished");return 0;}
 for(int a=0;a<C;a++)printf("C %d %s\n",a,comp[a].s().c_str());
 for(size_t i=part;i<Q.size();i+=parts){Beh bl;Res q{4,{},{},0,0,0};if(!grows(Q[i])&&onAll(Q[i],b,S,1000000000000LL)&&onLong(Q[i],bl)){Id p=names(b,U0),pl=names(bl);q=judge(p,pl,false);}
  printf("L %zu %d %zu %zu %d %d %d %s |",i,q.label,q.one.size(),q.two.size(),q.maxdist,q.fellLong,q.label==2?q.minColl:-1,Q[i].s().c_str());if(q.label==1)for(int a:q.one)printf(" %d",a);if(q.label==2)for(auto&z:q.two)printf(" %d,%d",z.first,z.second);puts("");if(i%200==(size_t)part)fflush(stdout);}
 puts("finished");}
