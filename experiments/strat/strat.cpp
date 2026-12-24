// STRAT: can a system find search from both ends itself? A strategy is a small program. Nothing in the language says "backwards", "inverse" or "both ends".
// Problem: find (x,y) in L x L with SPEC(x,y) = t. SPEC is a formula in the words f (one place) and g (two places); it can only be run forwards. Functions are given at 4 places, values 0..30.
// Program:  [for a,b in values: M[K1(a,b),K2(a,b)] <- a or b]   for y in L: C[c(y)] <- y   for x in L: y <- C[e(t,x)], propose (x,y)
// The language: loops, the words, and a memory written under a key and read under a key. M is optional. e may use f, g and M. Every proposal is checked by running SPEC forwards.
// Bill: 1 per word applied to a value or a 4-place vector, 1 per store, look-up, proposal. ./strat SEED MODE ...
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <random>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;typedef long long ll;typedef mt19937_64 R;const int P=31;typedef array<uint8_t,4> V;struct H4{size_t operator()(const V&v)const{uint32_t x;memcpy(&x,&v,4);return x*0x9E3779B97F4A7C15ull>>20;}};
struct Ex{int op,a,b,n;};                       // op 0,1 leaves; 2 f; 3 g; 4 M; 5 S = the problem itself run forwards. a,b = indices, n = words
struct Dom{uint8_t f[P];uint8_t g[P][P];};
Dom domain(R&r,int kind){Dom d;for(int i=0;i<P;i++)d.f[i]=i;shuffle(d.f,d.f+P,r);if(kind==0)for(int i=0;i<P;i++)for(int j=0;j<P;j++)d.g[i][j]=(i+j)%P; // 0: addition modulo 31
 else if(kind==1){vector<int>p(P),q(P),s(P);for(int i=0;i<P;i++)p[i]=q[i]=s[i]=i;shuffle(p.begin(),p.end(),r);shuffle(q.begin(),q.end(),r);shuffle(s.begin(),s.end(),r);for(int i=0;i<P;i++)for(int j=0;j<P;j++)d.g[i][j]=s[(p[i]+q[j])%P];} // 1: scrambled Latin square, no zero, not commutative
 else for(int i=0;i<P;i++)for(int j=0;j<P;j++)d.g[i][j]=r()%P;return d;}              // 2: arbitrary table, no unique inverse
struct Lib{vector<Ex>e;vector<int>st;};                                                    // all formulas by number of words, no merging
Lib lib(int mx,bool M,bool S=false){Lib l;l.st={0,0};l.e={{0,0,0,1},{1,0,0,1}};l.st.push_back(2);for(int n=2;n<=mx;n++){for(int i=l.st[n-1];i<l.st[n];i++)l.e.push_back({2,i,0,n});for(int k=1;k<=n-2;k++)for(int i=l.st[k];i<l.st[k+1];i++)for(int j=l.st[n-1-k];j<l.st[n-k];j++){l.e.push_back({3,i,j,n});if(M)l.e.push_back({4,i,j,n});if(S)l.e.push_back({5,i,j,n});}l.st.push_back(l.e.size());}return l;}
string str(const Lib&l,int i,const char*u,const char*v){auto&e=l.e[i];if(e.op<2)return e.op?v:u;string s=e.op==2?"f(":e.op==3?"g(":e.op==5?"PROBLEM(":"M[";s+=str(l,e.a,u,v);if(e.op>2)s+=","+str(l,e.b,u,v);return s+(e.op==4?"]":")");}
bool uses(const Lib&l,int i,int leaf){auto&e=l.e[i];if(e.op<2)return e.op==leaf;return uses(l,e.a,leaf)||(e.op>2&&uses(l,e.b,leaf));}
struct Prog{int k1,k2,val,c,e;int size;};                                                  // k1=-1: no M
struct World{Dom d;Lib K,E,B;int spec;vector<V>L,T;};
uint8_t ev(const World&w,const Lib&l,int i,uint8_t a,uint8_t b,const int16_t*M,bool&ok,ll&u){auto&e=l.e[i];if(e.op<2)return e.op?b:a;uint8_t x=ev(w,l,e.a,a,b,M,ok,u);if(!ok)return 0;u++;if(e.op==2)return w.d.f[x];uint8_t y=ev(w,l,e.b,a,b,M,ok,u);if(!ok)return 0;if(e.op==3)return w.d.g[x][y];if(e.op==5)return ev(w,w.B,w.spec,x,y,nullptr,ok,u);int z=M[x*P+y];if(z<0){ok=false;return 0;}return z;}
V evv(const World&w,const Lib&l,int i,const V&a,const V&b,const int16_t*M,bool&ok,ll&u){V r;ll k=0;for(int q=0;q<4;q++){ll z=0;r[q]=ev(w,l,i,a[q],b[q],M,ok,z);k=max(k,z);if(!ok)break;}u+=k;return r;}
struct Out{int solved;ll cost;};
// run on the targets of a world; stops when cap is passed
Out run(const World&w,const Prog&p,ll cap,int need=0){ll u=0;int s=0;static int16_t M[P*P];bool ok=true;if(p.k1>=0){fill(M,M+P*P,-1);for(int a=0;a<P;a++)for(int b=0;b<P;b++){ll z=0;int x=ev(w,w.K,p.k1,a,b,nullptr,ok,z),y=ev(w,w.K,p.k2,a,b,nullptr,ok,z);M[x*P+y]=p.val?b:a;u+=z+1;}}
 unordered_map<V,int,H4>C;for(size_t i=0;i<w.L.size();i++){V k=evv(w,w.K,p.c,w.L[i],w.L[i],nullptr,ok,u);C[k]=i;u++;}
 int done=0;for(auto&t:w.T){bool hit=false;for(auto&x:w.L){ok=true;V k=evv(w,w.E,p.e,t,x,M,ok,u);u++;if(u>cap)return{s,u};if(!ok)continue;auto it=C.find(k);if(it==C.end())continue;bool k2=true;if(evv(w,w.B,w.spec,x,w.L[it->second],nullptr,k2,u)==t){hit=true;break;}}s+=hit;done++;if(!hit&&need&&done-s>=need)return{s,u};}return{s,u};}
ll brute(const World&w){ll u=0;for(auto&t:w.T){bool h=false;for(auto&x:w.L){for(auto&y:w.L){bool ok=true;if(evv(w,w.B,w.spec,x,y,nullptr,ok,u)==t){h=true;break;}}if(h)break;}}return u;}
World make(R&r,int kind,const Lib&K,const Lib&E,const Lib&B,int spec,int N,int nt){World w;w.d=domain(r,kind);w.K=K;w.E=E;w.B=B;w.spec=spec;for(int i=0;i<N;i++){V v;for(auto&x:v)x=r()%P;w.L.push_back(v);}ll z=0;bool ok=true;for(int i=0;i<nt;i++)w.T.push_back(evv(w,B,spec,w.L[r()%N],w.L[r()%N],nullptr,ok,z));return w;}
// a strategy is accepted if it solves all practice targets for less than trying all pairs
// programs of one size, in random order. mem: may M be used
vector<Prog> ofsize(const Lib&K,const Lib&E,int s,bool mem,R&r){vector<Prog>v;auto cnt=[&](const Lib&l,int k){return k>=1&&k+1<(int)l.st.size();};
 for(int nc=1;nc<s;nc++)if(cnt(K,nc))for(int c=K.st[nc];c<K.st[nc+1];c++)if(!uses(K,c,1)){int m=s-nc;if(cnt(E,m))for(int e=E.st[m];e<E.st[m+1];e++){bool u=false;auto go=[&](auto&self,int i)->void{auto&x=E.e[i];if(x.op==4)u=true;if(x.op>=2)self(self,x.a);if(x.op>2)self(self,x.b);};go(go,e);if(!u)v.push_back({-1,0,0,c,e,s});}
   if(mem)for(int ne=3;ne<=m-2;ne++)if(cnt(E,ne))for(int e=E.st[ne];e<E.st[ne+1];e++){bool u=false;auto go=[&](auto&self,int i)->void{auto&x=E.e[i];if(x.op==4)u=true;if(x.op>=2)self(self,x.a);if(x.op>2)self(self,x.b);};go(go,e);if(!u)continue;
     for(int n1=1;n1<m-ne;n1++){int n2=m-ne-n1;if(cnt(K,n1)&&cnt(K,n2))for(int a=K.st[n1];a<K.st[n1+1];a++)for(int b=K.st[n2];b<K.st[n2+1];b++)for(int z=0;z<2;z++)v.push_back({a,b,z,c,e,s});}}}
 shuffle(v.begin(),v.end(),r);return v;}
struct Found{bool ok;Prog p;ll tried,bill;};
// tries strategies by size; accepted if every practice target of every practice world is solved for less than trying all pairs
Found search(const vector<World>&W,const Lib&K,const Lib&E,int smax,bool mem,R&r){Found f{false,{},0,0};vector<ll>bb;for(auto&w:W)bb.push_back(brute(w));for(auto b:bb)f.bill+=b;vector<World>one=W;for(auto&w:one)w.T.resize(1);
 for(int s=2;s<=smax;s++)for(auto&p:ofsize(K,E,s,mem,r)){f.tried++;Out a=run(one[0],p,bb[0],1);f.bill+=a.cost;if(!a.solved)continue;bool g=true;for(size_t i=0;i<W.size()&&g;i++){Out b=run(W[i],p,bb[i],1);f.bill+=b.cost;g=b.solved==(int)W[i].T.size()&&b.cost<bb[i];}if(g){f.ok=true;f.p=p;return f;}}return f;}
string show(const World&w,const Prog&p){string s;if(p.k1>=0)s="for a,b: M["+str(w.K,p.k1,"a","b")+","+str(w.K,p.k2,"a","b")+"]<-"+(p.val?"b":"a")+"; ";s+="for y: C["+str(w.K,p.c,"y","y")+"]<-y; for x: y<-C["+str(w.E,p.e,"t","x")+"]";return s;}
