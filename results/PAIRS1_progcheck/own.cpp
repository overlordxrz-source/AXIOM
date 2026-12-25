// Own counter for PAIRS1, written from the text (research/preregistrations/PAIRS1.md) plus the word definitions of LIFT. Written before pairs.cpp was opened.
// brute force: every pair of companions tried on every loop, exact numbers (128 bit with overflow test, else 8192 bit), no hashing of keys, no shortcut.
// usage: own OPS ITEMS TELL_LO TELL_HI PIECE_HI WLEN OLDH SAMEVAL HFREE [OUT]     OPS like amue.. letters: a add, M max, m min, e els, u mul, q eq ; ITEMS like 0,1
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
typedef __int128 I; typedef _BitInt(8192) B;
struct Ovf{};
template<class T> struct V{bool none; T v;};
template<class T> static T addx(T a,T b); template<class T> static T mulx(T a,T b);
template<> I addx<I>(I a,I b){I r; if(__builtin_add_overflow(a,b,&r))throw Ovf(); return r;}
template<> I mulx<I>(I a,I b){I r; if(__builtin_mul_overflow(a,b,&r))throw Ovf(); return r;}
template<> B addx<B>(B a,B b){return a+b;}
template<> B mulx<B>(B a,B b){return a*b;}
// words
template<class T> static V<T> word(char o,const V<T>&a,const V<T>&b){
  switch(o){
    case 'a': if(a.none||b.none)return {true,0}; return {false,addx<T>(a.v,b.v)};
    case 'u': if(a.none||b.none)return {true,0}; return {false,mulx<T>(a.v,b.v)};
    case 'M': if(a.none)return b; if(b.none)return a; return a.v>b.v?a:b;
    case 'm': if(a.none)return b; if(b.none)return a; return a.v<b.v?a:b;
    case 'e': return a.none?b:a;
    case 'q': {bool s = a.none||b.none ? (a.none&&b.none) : a.v==b.v; return {false,(T)(s?1:0)};}
  } abort();
}
// expression: n words; n=2: side 0 o1(o2(p,q),r), side 1 o1(r,o2(p,q)). leaves: 0 v 1 x 2 zero 3 one 4 none 5 h
struct Ex{int n; char o1,o2; int p,q,r,side;};
template<class T> static V<T> evx(const Ex&e,const V<T>*L){
  if(e.n==0)return L[e.p]; if(e.n==1)return word<T>(e.o1,L[e.p],L[e.q]);
  V<T> z=word<T>(e.o2,L[e.p],L[e.q]); return e.side?word<T>(e.o1,L[e.r],z):word<T>(e.o1,z,L[e.r]);
}
static string nm(char o){switch(o){case 'a':return "add";case 'u':return "mul";case 'M':return "max";case 'm':return "min";case 'e':return "els";}return "eq";}
static string txt(const Ex&e){static const char*L[]={"v","x","0","1","none","h"}; if(e.n==0)return L[e.p];
  if(e.n==1)return nm(e.o1)+"("+L[e.p]+","+L[e.q]+")"; string z=nm(e.o2)+"("+L[e.p]+","+L[e.q]+")"; return e.side?nm(e.o1)+"("+L[e.r]+","+z+")":nm(e.o1)+"("+z+","+L[e.r]+")";}
static vector<Ex> all(const string&ops,int leaves,int maxn){vector<Ex>v; for(int p=0;p<leaves;p++)v.push_back({0,0,0,p,0,0,0});
  for(char o:ops)for(int p=0;p<leaves;p++)for(int q=0;q<leaves;q++)v.push_back({1,o,0,p,q,0,0});
  if(maxn>1)for(char o:ops)for(char o2:ops)for(int p=0;p<leaves;p++)for(int q=0;q<leaves;q++)for(int r=0;r<leaves;r++)for(int s=0;s<2;s++)v.push_back({2,o,o2,p,q,r,s}); return v;}
static bool usesH(const Ex&e){return e.p==5||(e.n>=1&&e.q==5)||(e.n==2&&e.r==5);}
struct Prog{bool hasH; Ex h; int hi; Ex a; int ai;}; // start values index 0:0 1:1 2:none
static string ptxt(const Prog&p){static const char*S[]={"0","1","none"}; string s; if(p.hasH)s="h="+string(S[p.hi])+"; h<-"+txt(p.h)+" | "; return s+"v="+S[p.ai]+"; v<-"+txt(p.a);}
template<class T> static V<T> startv(int i){return i==2?V<T>{true,0}:V<T>{false,(T)i};}
// canonical 128-bit key of a value
struct K2{uint64_t a,b; bool operator<(const K2&o)const{return a!=o.a?a<o.a:b<o.b;} bool operator==(const K2&o)const{return a==o.a&&b==o.b;}};
static K2 keyI(const V<I>&v){ if(v.none)return {0x8000000000000001ull,0}; return {(uint64_t)(v.v>>64),(uint64_t)v.v}; }
static K2 keyB(const V<B>&v){ if(v.none)return {0x8000000000000001ull,0}; B lim=((B)1)<<120; if(v.v<lim&&v.v>-lim){I x=(I)v.v; return {(uint64_t)(x>>64),(uint64_t)x};}
  // beyond 120 bits: two independent 64-bit hashes over all 128 limbs (exact value is canonical in two's complement)
  uint64_t w[128]; memcpy(w,&v.v,1024); uint64_t r1=0x9E3779B97F4A7C15ull,r2=0xC2B2AE3D27D4EB4Full; for(int i=0;i<128;i++){r1=(r1^w[i])*0xFF51AFD7ED558CCDull;r1^=r1>>32;r2=(r2+w[i])*0xC4CEB9FE1A85EC53ull;r2^=r2>>29;} return {0x4000000000000000ull|(r1>>2),r2}; }
int k; vector<int>A;
// lists numbered: st[d]+ code base k, first item most significant
vector<long>st;
struct Beh{vector<K2>b; bool big;};
template<class T> static void runp(const Prog&p,int D,bool oldh,vector<K2>&out,K2(*key)(const V<T>&)){
  long S=st[D+1]; vector<V<T>>v(S),h(p.hasH?S:0); out.resize(S); v[0]=startv<T>(p.ai); if(p.hasH)h[0]=startv<T>(p.hi); out[0]=key(v[0]);
  for(int d=1;d<=D;d++)for(long i=st[d];i<st[d+1];i++){long r=i-st[d],par=st[d-1]+r/k; V<T>L[6]; L[0]=v[par];L[1]={false,(T)A[r%k]};L[2]={false,0};L[3]={false,1};L[4]={true,0};
    if(p.hasH){V<T>H[6]; for(int j=1;j<5;j++)H[j]=L[j]; H[0]=h[par]; h[i]=evx<T>(p.h,H); L[5]=oldh?h[par]:h[i];}
    v[i]=evx<T>(p.a,L); out[i]=key(v[i]);}
}
static bool runany(const Prog&p,int D,bool oldh,vector<K2>&out){ try{runp<I>(p,D,oldh,out,keyI);return false;}catch(Ovf&){runp<B>(p,D,oldh,out,keyB);return true;} }
static string bytes(const vector<K2>&b,long from,long to){return string((const char*)&b[from],(to-from)*sizeof(K2));}
static vector<int> partn(const vector<K2>&b,long from,long to){map<K2,int>m; vector<int>r; for(long i=from;i<to;i++)r.push_back(m.emplace(b[i],(int)m.size()).first->second); return r;}
// growth. reachable set of (h,v) after n items; values clamped at +-1e30 (kept with sign). exact unless pruned
struct St{V<I>h,v;};
static I CL=(I)2000000000000ll; static V<I> cl(V<I>a){if(!a.none){if(a.v>CL)a.v=CL;if(a.v<-CL)a.v=-CL;}return a;}
// returns largest |v| seen in the reachable set after n1 and n2 items; pruned set flagged
static void reach(const Prog&p,bool oldh,const vector<int>&marks,vector<I>&mx,bool&pruned,bool anytime,size_t cap){
  auto less=[](const St&a,const St&b){if(a.h.none!=b.h.none)return a.h.none; if(a.h.v!=b.h.v)return a.h.v<b.h.v; if(a.v.none!=b.v.none)return a.v.none; return a.v.v<b.v.v;}; auto eq=[&](const St&a,const St&b){return !less(a,b)&&!less(b,a);};
  vector<St>cur={{p.hasH?startv<I>(p.hi):V<I>{true,0},startv<I>(p.ai)}}; pruned=false; mx.clear(); size_t mi=0;
  for(int n=1;mi<marks.size();n++){vector<St>nx; nx.reserve(cur.size()*k); for(auto&s:cur)for(int x:A){V<I>L[6]; L[0]=s.v;L[1]={false,(I)x};L[2]={false,0};L[3]={false,1};L[4]={true,0}; St t; t.h=s.h; 
      if(p.hasH){V<I>H[6]; for(int j=1;j<5;j++)H[j]=L[j]; H[0]=s.h; t.h=cl(evx<I>(p.h,H)); L[5]=oldh?s.h:t.h;}
      // evaluate with clamping inside: values are at most 1e30, one product of two is 1e60 > 1.7e38, so evaluate by the big type when needed
      try{t.v=cl(evx<I>(p.a,L));}catch(Ovf&){V<B>M[6]; for(int j=0;j<6;j++)M[j]={L[j].none,(B)L[j].v}; V<B>z=evx<B>(p.a,M); B c=(B)CL; if(!z.none){if(z.v>c)z.v=c;if(z.v<-c)z.v=-c;} t.v={z.none,(I)z.v};}
      nx.push_back(t);} 
    sort(nx.begin(),nx.end(),less); nx.erase(unique(nx.begin(),nx.end(),eq),nx.end());
    if(nx.size()>cap){pruned=true; vector<St>keep; // keep extremes in v and h, and an even spread
      auto av=[](const V<I>&a){return a.none?(I)0:a.v<0?-a.v:a.v;}; vector<St>t=nx; sort(t.begin(),t.end(),[&](const St&a,const St&b){return av(a.v)>av(b.v);}); for(size_t i=0;i<cap/4;i++)keep.push_back(t[i]);
      sort(t.begin(),t.end(),[&](const St&a,const St&b){return av(a.h)>av(b.h);}); for(size_t i=0;i<cap/4;i++)keep.push_back(t[i]); for(size_t i=0;i<cap/4;i++)keep.push_back(nx[i*(nx.size()/(cap/4))]);
      sort(keep.begin(),keep.end(),less); keep.erase(unique(keep.begin(),keep.end(),eq),keep.end()); nx=keep;}
    cur=nx; if(n==marks[mi]){I m=0; for(auto&s:cur)if(!s.v.none){I a=s.v.v<0?-s.v.v:s.v.v; if(a>m)m=a;} mx.push_back(m); mi++;}
  }
}
int main(int c,char**w){
  string ops=w[1]; for(char*t=strtok(w[2],",");t;t=strtok(nullptr,","))A.push_back(atoi(t)); k=A.size();
  {set<int>s(A.begin(),A.end()); bool all=true; for(int a:s)if(a<-1||a>2)all=false; if(all&&s.size()>=3){printf("refused: loops over these items could belong to the wide family\n");return 1;}}
  int lo=atoi(w[3]),hi=atoi(w[4]),ph=atoi(w[5]),wl=atoi(w[6]); bool oldh=atoi(w[7]),sameval=atoi(w[8]); int hfree=atoi(w[9]); const char*outf=c>10?w[10]:nullptr;
  int D=max(hi,ph+wl); st={0}; long q=1; for(int d=0;d<=D+1;d++){st.push_back(st.back()+q);q*=k;}
  long T0=st[lo],T1=st[hi+1]; // lists used to tell loops apart
  // helpers and helper-free running values, told apart by value on ALL lists from the empty one
  auto e1=all(ops,5,1),e2=all(ops,5,2),e2h=all(ops,6,2);
  struct R{Prog p; vector<K2>b; bool big;};
  vector<R>help,comp0; set<string>sh,sc; long nfree=0;
  for(auto&e:e1)for(int i=0;i<3;i++){Prog p{false,{},0,e,i}; vector<K2>b; bool g=runany(p,D,oldh,b); if(sh.insert(bytes(b,0,st[D+1])).second)help.push_back({p,b,g});}
  // companions: up to two words, one per partition of the lists T0..T1, constants on those lists left out; also count by value
  set<vector<int>>cp; set<string>cv; vector<R>comp; int cconst=0,cgrow=0,cpr=0; int mxA=0; for(int a:A)mxA=max(mxA,abs(a)); vector<string>grown;
  set<string>freeAns; vector<R>freel; set<string> seenfree; set<string>fv;
  for(auto&e:e2)for(int i=0;i<3;i++){Prog p{false,{},0,e,i}; vector<K2>b; bool g=runany(p,D,oldh,b); fv.insert(bytes(b,T0,T1)); if(!seenfree.insert(bytes(b,0,st[D+1])).second)continue; freel.push_back({p,b,g});}
  setvbuf(stdout,0,_IOLBF,0);printf("helper-free running values: different on all lists up to %d: %zu; different values on lists %d..%d: %zu; helpers (<=1 word): %zu\n",D,freel.size(),lo,hi,fv.size(),help.size());
  fflush(stdout);
  int bad4=0; for(auto&r:freel){vector<I>m; bool pr; reach(r.p,oldh,{64,128},m,pr,false,700); I b64=(I)4*2*64,b128=(I)4*2*128; bool g=m[0]>b64||m[1]>b128; I c64=(I)4*mxA*64,c128=(I)4*mxA*128; bool g2=m[0]>c64||m[1]>c128; if(g!=g2)bad4++; if(pr&&!g){cpr++;printf("UNDECIDED growth %s\n",ptxt(r.p).c_str());}
    vector<int>P=partn(r.b,T0,T1); if(*max_element(P.begin(),P.end())==0){cconst++;continue;} if(g){cgrow++;grown.push_back(ptxt(r.p));continue;} if(cp.insert(P).second)comp.push_back(r); cv.insert(bytes(r.b,T0,T1));}
  printf("companions: constants left out %d, grow %d, kept (different partitions of lists %d..%d) %zu, by value %zu, bound with largest item differs for %d, undecided %d; pairs %zu\n",cconst,cgrow,lo,hi,comp.size(),cv.size(),bad4,cpr,comp.size()*(comp.size()-1)/2);
  // loops
  vector<R>loops; set<string>lv; set<vector<int>>lp; long tot=0,nv=0,np=0,nbig=0;
  auto addl=[&](const Prog&p){tot++; vector<K2>b; bool g=runany(p,hi,oldh,b); bool isnew; if(sameval){isnew=lv.insert(bytes(b,T0,T1)).second;} else isnew=lp.insert(partn(b,T0,T1)).second; if(isnew){g=runany(p,D,oldh,b); loops.push_back({p,b,g}); if(g)nbig++;}};
  if(hfree==1)for(auto&e:e2)for(int i=0;i<3;i++)addl({false,{},0,e,i});
  long nf=loops.size(); if(hfree==2){for(auto&e:e2)for(int i=0;i<3;i++)addl({false,{},0,e,i}); loops.clear();}
  for(auto&h:help)for(auto&e:e2h){if(!usesH(e))continue; for(int i=0;i<3;i++)addl({true,h.p.a,h.p.ai,e,i});}
  printf("programs %ld, loops %zu (of them helper-free %ld), with numbers beyond 127 bits %ld\n",tot,loops.size(),hfree==1?nf:0,nbig); fflush(stdout);
  if(getenv("GENONLY"))return 0;
  // pieces
  long P0=st[lo],P1=st[ph+1]; int np_=P1-P0; long W0=st[wl],nw=st[wl+1]-st[wl];
  auto len=[&](long i){int d=0; while(st[d+1]<=i)d++; return d;}; vector<int>ln(np_); for(int i=0;i<np_;i++)ln[i]=len(P0+i); vector<long>pw(D+2,1); for(int d=1;d<=D+1;d++)pw[d]=pw[d-1]*k;
  auto cat=[&](long u,int lu,long v,int lv_){return st[lu+lv_]+(u-st[lu])*pw[lv_]+(v-st[lv_]);};
  struct Q{vector<int>own,suc;int no,ns;};
  auto mk=[&](const vector<K2>&b){Q z; map<K2,int>m; map<string,int>s; for(int i=0;i<np_;i++){long u=P0+i; z.own.push_back(m.emplace(b[u],(int)m.size()).first->second); vector<K2>t; for(long j=0;j<nw;j++){t.push_back(b[cat(u,ln[i],W0+j,wl)]);t.push_back(b[cat(W0+j,wl,u,ln[i])]);} z.suc.push_back(s.emplace(string((char*)&t[0],t.size()*sizeof(K2)),(int)s.size()).first->second);} z.no=m.size();z.ns=s.size();return z;};
  // Z enough: pieces with equal own values (all members) have equal successor signatures (all members)
  auto enough=[&](const vector<const Q*>&Z){static vector<int>tab; long sz=1; for(auto*z:Z)sz*=z->no; if(sz<(1<<24)){ static vector<int>stamp; static int now=0; if((long)tab.size()<sz){tab.resize(sz);stamp.resize(sz,0);} now++; for(int i=0;i<np_;i++){long key=0; for(auto*z:Z)key=key*z->no+z->own[i]; if(stamp[key]!=now){stamp[key]=now;tab[key]=i;} else {int j=tab[key]; for(auto*z:Z)if(z->suc[i]!=z->suc[j])return false;}} return true;}
    map<vector<int>,int>m; for(int i=0;i<np_;i++){vector<int>key; for(auto*z:Z)key.push_back(z->own[i]); auto it=m.emplace(key,i); if(!it.second){int j=it.first->second; for(auto*z:Z)if(z->suc[i]!=z->suc[j])return false;}} return true;};
  vector<Q>cq; for(auto&r:comp)cq.push_back(mk(r.b));
  FILE*f=outf?fopen(outf,"w"):nullptr; if(f){for(size_t i=0;i<comp.size();i++)fprintf(f,"C\t%zu\t%s\n",i,ptxt(comp[i].p).c_str());}
  long cnt[6]={0},und=0,both[4]={0}; for(size_t li=0;li<loops.size();li++){auto&l=loops[li]; Q z=mk(l.b); vector<I>m; bool pr; reach(l.p,oldh,{256},m,pr,true,600); bool g=m[0]>(I)1000000000000ll; if(pr&&!g)und++;
    bool n0=enough({&z}); vector<int>s1; for(size_t a=0;a<cq.size();a++)if(enough({&z,&cq[a]}))s1.push_back(a); vector<pair<int,int>>s2; for(size_t a=0;a<cq.size();a++)for(size_t b=a+1;b<cq.size();b++)if(enough({&z,&cq[a],&cq[b]}))s2.push_back({a,b});
    int lab=n0?0:s1.size()?1:s2.size()?2:3; if(g)both[lab]++; else cnt[lab]++; if(g)cnt[4]++;
    if(f){char e[64]; snprintf(e,64,"%.4g",(double)m[0]); fprintf(f,"L\t%s\t%d\t%d\t%s%s\t",ptxt(l.p).c_str(),lab,(int)g,e,pr?"~":""); for(int a:s1)fprintf(f,"%d ",a); fprintf(f,"\t"); for(auto&x:s2)fprintf(f,"%d,%d ",x.first,x.second); fprintf(f,"\n");}}
  printf("exact part only. labels among loops that do not grow: nothing %ld, one %ld, pair %ld, no pair %ld; grows %ld (these would be: nothing %ld, one %ld, pair %ld, none %ld); growth undecided (pruned, below limit) %ld\n",cnt[0],cnt[1],cnt[2],cnt[3],cnt[4],both[0],both[1],both[2],both[3],und);
}
