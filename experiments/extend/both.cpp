// EXTEND1, added AFTER the registered run and its review (exploratory): search from both ends on the registered fields. Own code for the search; fields, lists and helper choice come from extend.cpp unchanged.
// ./both W FIELD0 FIELDS B LIMIT     LIMIT = backward steps allowed per function (20 x LIMIT is taken off the list, so the total stays B)
// Backward: 12 answers known. A state is a 12-value target. Steps, 1 calculation each: undo phi, or subtract a listed function. A state that equals a listed function on the 12 places gives a whole expression, which is proposed (1 question).
#define main ext_main
#include "extend.cpp"
#undef main
#include <queue>
#include <unordered_map>
#include <unordered_set>
typedef array<uint8_t,12> V;
struct Both{const vector<const List*>&ls;const array<int,31>&o;const F&phi;F inv;vector<const F*>fs;unordered_map<uint64_t,int>ix;
 V cut(const F&f){V v;for(int i=0;i<12;i++)v[i]=f[o[i]];return v;}
 Both(const vector<const List*>&l,const array<int,31>&o_,const F&p):ls(l),o(o_),phi(p){for(int i=0;i<P;i++)inv[phi[i]]=i;for(auto x:ls)for(auto&e:x->e){if(ix.emplace(hs(cut(e.f)),(int)fs.size()).second)fs.push_back(&e.f);}}
 // returns 1 solved, 0 not; adds calculations and wrong proposals
 bool go(const F&X,ll lim,ll&used,int&wrong){struct S{V v;double c;int from,f;};vector<S>s;unordered_set<uint64_t>seen;typedef tuple<double,int,int>T;priority_queue<T,vector<T>,greater<T>>q;ll u=0;bool ok=false;
  auto full=[&](int k,int leaf){F r=*fs[leaf];for(;k>0;k=s[k].from){if(s[k].f<0)for(auto&x:r)x=phi[x];else for(int i=0;i<P;i++)r[i]=(r[i]+(*fs[s[k].f])[i])%P;}return r;};
  auto put=[&](const V&v,double c,int from,int f){uint64_t h=hs(v);if(!seen.insert(h).second)return false;s.push_back({v,c,from,f});int k=s.size()-1;q.emplace(c+4+2*log2(2.),k,-1);auto it=ix.find(h);if(it!=ix.end()&&cut(*fs[it->second])==v){if(full(k,it->second)==X){ok=true;return true;}wrong++;}return false;};
  if(put(cut(X),0,-1,-1)){used+=u;return true;}
  while(!q.empty()&&u<lim){auto[c,k,i]=q.top();q.pop();V v=s[k].v;double b=s[k].c;u++;if(i<0){for(auto&x:v)x=inv[x];if(put(v,b+4,k,-1))break;}else{const F&f=*fs[i];for(int j=0;j<12;j++)v[j]=(v[j]+P-f[o[j]])%P;if(put(v,b+4+2*log2(i+2.),k,i))break;}if(i+1<(int)fs.size())q.emplace(b+4+2*log2(i+3.),k,i+1);}
  used+=u;return ok;}};
int main(int ac,char**av){int W=atoi(av[1]),f0=atoi(av[2]),nf=atoi(av[3]);ll B=atoll(av[4]),lim=atoll(av[5]);const ll c=B/800;const int part=2,ar=2;
 for(int fd=f0;fd<f0+nf;fd++){ // same drawing as extend.cpp, part 2
  R g(1000003ull*fd+7*part+W);Lang Lp;F phi;for(int i=0;i<P;i++)phi[i]=i;do shuffle(phi.begin(),phi.end(),g);while(line(phi));gphi=phi;Lp.one.push_back(phi);G H;H.fill(0);
  if(W){Ex b;do{b=draw(g,W,ar,.6,true);for(int x=0;x<P;x++)for(int y=0;y<P;y++)H[x*P+y]=ev(b,x,y,phi,H);}while(cnt(b,10)<2||!cnt(b,0)||!cnt(b,3)||flat(H,ar));}
  vector<F>T,X;vector<char>hT,hX;set<F>seen;auto task=[&](vector<F>&V,vector<char>&h,int more){while(true){bool uh=W&&g()%2;Ex e;if(uh)e=draw(g,3+more+g()%3,ar,.5,false);else e=more?draw(g,8+g()%7,0,.5,false):draw(g,4+g()%5,0,.5,false);if(uh&&!cnt(e,100))continue;if(!uh&&!cnt(e,10))continue;F f;for(int x=0;x<P;x++)f[x]=ev(e,x,0,phi,H);if(line(f)||seen.count(f))continue;seen.insert(f);V.push_back(f);h.push_back(min(2,cnt(e,100)));return;}};
  for(int i=0;i<10;i++)task(T,hT,0);for(int i=0;i<20;i++)task(X,hX,2);array<int,31>o;for(int i=0;i<P;i++)o[i]=i;shuffle(o.begin(),o.end(),g);
  auto out=[&](const char*n,int ok,ll used,int wrong){printf("%d %d %s ok %d used %lld wrong %d\n",W,fd,n,ok,used,wrong);};
  auto arm=[&](const char*n,const vector<const List*>&ls,ll spent){Both b(ls,o,phi);int ok=0,wr=0;ll u=spent;for(auto&x:X){bool in=false;for(auto l:ls)in|=l->find(x)>=0;ok+=in||b.go(x,lim,u,wr);}out(n,ok,u,wr);
   int bad=0;ll z=0;int w2=0;for(int i=0;i<20;i++){F r;for(auto&v:r)v=g()%P;bad+=b.go(r,lim,z,w2);}if(bad)printf("%d %d %s NOISE SOLVED %d\n",W,fd,n,bad);};
  auto listed=[&](const vector<const List*>&ls){int k=0;for(auto&x:X){bool in=false;for(auto l:ls)in|=l->find(x)>=0;k+=in;}return k;};
  {List l=build(Lp,B);out("plain",listed({&l}),l.used,0);} {List l=build(Lp,B-20*lim);arm("both",{&l},l.used);}
  // effect, chosen exactly as registered; then its list, without and with the backward search
  List E=build(Lp,B*2/5);vector<int>tr;vector<ll>old(10,E.used);for(int i=0;i<10;i++){int k=E.find(T[i]);if(k>=0){tr.push_back(k);old[i]=E.e[k].pos;}}
  Lang Lo=Lp;{double n[4]={1,1,1,1};auto go=[&](auto&self,int r)->void{const Ent&e=E.e[r];n[e.op==0?0:e.op==1?1:e.op==2?2:3]++;if(e.op>=2){self(self,e.a);if(e.op==2)self(self,e.b);}};for(int t:tr)go(go,t);double z=n[0]+n[1]+n[2]+n[3];for(int i=0;i<4;i++)Lo.pr[i]=n[i]/z;}
  ll u=E.used;vector<Cand>C=cands(E,tr,u);double bh=-1e9;size_t bi=0;for(size_t i=0;i<C.size()&&u+3*c<B*3/5;i++){double h=hits(with(Lo,C[i]),3*c,T,u,old);if(h>bh){bh=h;bi=i;}}Lang L=C.empty()?Lo:with(Lo,C[bi]);if(C.empty())u=E.used;
  {List l=build(L,B-u);out("effect",listed({&E,&l}),u+l.used,0);} {List l=build(L,B-u-20*lim);arm("effect+both",{&E,&l},u+l.used);}
  fflush(stdout);}}
