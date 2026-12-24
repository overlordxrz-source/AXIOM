// What a self-made word adds to search from both ends: order, price, or neither. See research/designs/HELPER_OR_ORDER.md. Fields and helper choice from extend.cpp unchanged.
// ./decomp W FIELD0 FIELDS B HORIZON K      K = answers known before the backward search
#define main ext_main
#include "extend.cpp"
#undef main
#include <functional>
#include <queue>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
typedef array<uint8_t,12> V; F PHI;
struct Body{int op,v;vector<Body>k;};                                       // op 0 = first place, 3 = second place, 1 number, 2 plus, 10 phi
uint64_t mix(uint64_t a,uint64_t b,int op){a=a*0x9E3779B97F4A7C15ull+b;a^=a>>31;a*=0xD6E8FEB86659FD93ull;a^=a>>29;return a*1000003ull+op;}
struct Bill{int mode=0;const Body*b=nullptr;unordered_set<uint64_t>seen;int ops=0;     // mode 0: helper costs 1; 1: old words, cached; 2: old words, no cache
 ll pay(int op,const F&a,const F*c){if(mode!=1)return 1;uint64_t x=hs(a),y=c?hs(*c):0;if(op==2&&x>y)swap(x,y);return seen.insert(mix(x,y,op)).second;}
 F run(const Body&t,const F&x,const F*y,ll&u){if(t.op==0)return x;if(t.op==3)return *y;if(t.op==1){F f;f.fill(t.v);return f;}F a=run(t.k[0],x,y,u);if(t.op==10){u+=pay(10,a,nullptr);for(auto&v:a)v=PHI[v];return a;}F c=run(t.k[1],x,y,u);u+=pay(2,a,&c);for(int i=0;i<P;i++)a[i]=(a[i]+c[i])%P;return a;}
 ll helper(const F&x,const F*y,const F&want){if(!mode)return 1;ll u=0;F r=run(*b,x,y,u);if(r!=want){fprintf(stderr,"BODY WRONG\n");exit(3);}return u;}};
List build2(Lang L,ll cap,Bill&bl){L.price();List l;l.tab.assign(1024,0);vector<int>st(1,0);F f;for(int n=1;n<400;n++){st.push_back(l.e.size());ll before=l.used;    // = build() with a price per step
  if(n==L.cu){for(int i=0;i<P;i++)f[i]=i;l.add(f,0,1,0,0);} if(n==L.cn)for(int k=0;k<P;k++){f.fill(k);l.add(f,1,1,k,0);}
  auto lo=[&](int s){return s<1?0:st[s];};auto hi=[&](int s){return s<1?0:st[s+1];};
  for(size_t k=0;k<L.one.size();k++){int s=n-L.co[k];if(s>=1)for(int x=lo(s),X=(s+1<(int)st.size()?hi(s):0);x<X;x++){if(l.used>=cap)return l;for(int q=0;q<P;q++)f[q]=L.one[k][l.e[x].f[q]];l.used+=k==0?bl.pay(10,l.e[x].f,nullptr):bl.helper(l.e[x].f,nullptr,f);l.add(f,10+k,l.e[x].size+1,x,0);}}
  for(int i=1;i<n;i++){int j=n-L.cp-i;if(j>=i)for(int x=lo(i),X=hi(i);x<X;x++)for(int y=i==j?x:lo(j),Y=hi(j);y<Y;y++){if(l.used>=cap)return l;l.used+=bl.pay(2,l.e[x].f,&l.e[y].f);for(int q=0;q<P;q++)f[q]=(l.e[x].f[q]+l.e[y].f[q])%P;l.add(f,2,l.e[x].size+l.e[y].size+1,x,y);}
   for(size_t k=0;k<L.two.size();k++){int j=n-L.ct[k]-i;if(j>=1)for(int x=lo(i),X=hi(i);x<X;x++)for(int y=lo(j),Y=hi(j);y<Y;y++){if(l.used>=cap)return l;F a=l.e[x].f,c=l.e[y].f;for(int q=0;q<P;q++)f[q]=L.two[k][a[q]*P+c[q]];l.used+=bl.helper(a,&c,f);l.add(f,100+k,l.e[x].size+l.e[y].size+1,x,y);}}}
  if(l.used==before&&n>200&&(int)l.e.size()==st[n])break;}return l;}
// richer order without a word: price of a word depends on the word above it, every number has its own price. kinds 0 u, 1 number, 2 plus, 3 phi; context 4 = top
struct Rich{int c[5][4],num[P];};
List buildr(const Rich&r,ll cap){List l;l.tab.assign(1024,0);vector<array<vector<int>,4>>b(1);F f;for(int n=1;n<400;n++){b.push_back({});auto put=[&](int kd,int op,int s,int x,int y){if(l.add(f,op,s,x,y))b[n][kd].push_back(l.e.size()-1);};
  if(n==1){for(int i=0;i<P;i++)f[i]=i;put(0,0,1,0,0);}for(int k=0;k<P;k++)if(r.num[k]==n){f.fill(k);put(1,1,1,k,0);}
  for(int t=0;t<4;t++){int j=n-r.c[3][t];if(j>=1)for(size_t q=0;q<b[j][t].size();q++){int x=b[j][t][q];if(l.used>=cap)return l;l.used++;for(int i=0;i<P;i++)f[i]=PHI[l.e[x].f[i]];put(3,10,l.e[x].size+1,x,0);}}
  for(int s=0;s<4;s++)for(int t=s;t<4;t++)for(int i=1;i<n;i++){int j=n-r.c[2][s]-r.c[2][t]-i;if(j<1||(s==t&&j<i))continue;for(size_t q=0;q<b[i][s].size();q++)for(size_t w=(s==t&&i==j)?q:0;w<b[j][t].size();w++){int x=b[i][s][q],y=b[j][t][w];if(l.used>=cap)return l;l.used++;for(int z=0;z<P;z++)f[z]=(l.e[x].f[z]+l.e[y].f[z])%P;put(2,2,l.e[x].size+l.e[y].size+1,x,y);}}}
 return l;}
struct Index{vector<const F*>fs;unordered_map<uint64_t,vector<int>>ix;const array<int,31>&o;int K;F inv;double cp,cf;unordered_set<uint64_t>all;
 uint64_t key(const V&v){V w=v;for(int i=K;i<12;i++)w[i]=0;return hs(w);}
 V cut(const F&f){V v;for(int i=0;i<12;i++)v[i]=f[o[i]];return v;}
 Index(const vector<const List*>&ls,const array<int,31>&o_,int K_,double cplus,double cphi):o(o_),K(K_),cp(cplus),cf(cphi){for(int i=0;i<P;i++)inv[PHI[i]]=i;size_t m=0;for(auto l:ls)m=max(m,l->e.size());for(size_t i=0;i<m;i++)for(auto l:ls)if(i<l->e.size())if(all.insert(hs(l->e[i].f)).second){ix[key(cut(l->e[i].f))].push_back(fs.size());fs.push_back(&l->e[i].f);}}
 bool has(const F&f){return all.count(hs(f));}};
struct Back{Index&I;const F&X;struct S{V v;double c;int from,f;};vector<S>s;unordered_set<uint64_t>seen;typedef tuple<double,int,int>T;priority_queue<T,vector<T>,greater<T>>q;int wrong=0;bool ok=false; // places K..11 carry pretended answers (7) as a fingerprint of the path only
 Back(Index&i,const F&x):I(i),X(x){V v=I.cut(X);for(int j=I.K;j<12;j++)v[j]=(7*j+3)%P;put(v,0,-1,-1);}
 F full(int k,int leaf){F r=*I.fs[leaf];for(;k>0;k=s[k].from){if(s[k].f<0)for(auto&x:r)x=PHI[x];else for(int i=0;i<P;i++)r[i]=(r[i]+(*I.fs[s[k].f])[i])%P;}return r;}
 void put(const V&v,double c,int from,int f){if(!seen.insert(hs(v)).second)return;s.push_back({v,c,from,f});int k=s.size()-1;q.emplace(c+I.cf,k,-1);auto it=I.ix.find(I.key(v));if(it!=I.ix.end())for(int leaf:it->second){if(I.cut(*I.fs[leaf])[0]!=v[0])continue;if(full(k,leaf)==X){ok=true;return;}wrong++;}}
 void step(){auto[c,k,i]=q.top();q.pop();V v=s[k].v;double b=s[k].c;if(i<0){for(auto&x:v)x=I.inv[x];put(v,b+I.cf,k,-1);}else{const F&f=*I.fs[i];for(int j=0;j<12;j++)v[j]=(v[j]+P-f[I.o[j]])%P;put(v,b+I.cp+2*log2(i+2.),k,i);}if(i+1<(int)I.fs.size())q.emplace(b+I.cp+2*log2(i+3.),k,i+1);}};
bool body2(const List&l,int r,int a,int b,Body&o){if(r==a){o={0,0,{}};return true;}if(r==b){o={3,0,{}};return true;}const Ent&e=l.e[r];if(e.op==0)return false;if(e.op==1){o={1,e.a,{}};return true;}Body p;if(!body2(l,e.a,a,b,p))return false;if(e.op==2){Body q;if(!body2(l,e.b,a,b,q))return false;o={2,0,{p,q}};}else o={10,0,{p}};return true;}
Body findbody(const List&l,const vector<int>&tr,const Cand&c){Body best;int bw=1e9;for(int t:tr){set<int>N;nodes(l,t,N);for(int r:N)if(l.e[r].size>=4){set<int>D;nodes(l,r,D);D.erase(r);vector<int>d(D.begin(),D.end());for(size_t i=0;i<d.size();i++)for(int j=-1;j<(int)i;j++){int a=d[i],b=j<0?-1:d[j],w=0;G o;bool sa=false,sb=false;if(!body1(l,r,a,b,o,sa,sb,w)||!sa||(b>=0&&!sb)||w>=bw||(b<0?1:2)!=c.ar)continue;
   if(o==c.two){body2(l,r,a,b,best);bw=w;}else if(b>=0){G q;for(int x=0;x<P;x++)for(int y=0;y<P;y++)q[x*P+y]=o[y*P+x];if(q==c.two){body2(l,r,b,a,best);bw=w;}}}}}if(bw==(int)1e9){fprintf(stderr,"NO BODY\n");exit(4);}return best;}
int main(int ac,char**av){int W=atoi(av[1]),f0=atoi(av[2]),nf=atoi(av[3]);ll B=atoll(av[4]);int hz=atoi(av[5]),K=atoi(av[6]);const ll c=B/800,Bl=B*4/5;const int part=2,ar=2;
 for(int fd=f0;fd<f0+nf;fd++){
  R g(1000003ull*fd+7*part+W),g2(77777777ull+fd*31ull+W);Lang Lp;F phi;for(int i=0;i<P;i++)phi[i]=i;do shuffle(phi.begin(),phi.end(),g);while(line(phi));gphi=PHI=phi;Lp.one.push_back(phi);G H;H.fill(0);
  auto helper=[&](R&r){G h;Ex b;do{b=draw(r,W,ar,.6,true);for(int x=0;x<P;x++)for(int y=0;y<P;y++)h[x*P+y]=ev(b,x,y,phi,h);}while(cnt(b,10)<2||!cnt(b,0)||!cnt(b,3)||flat(h,ar));return h;};if(W)H=helper(g);
  vector<F>T,X;set<F>seen;auto task=[&](R&g,vector<F>&V,int more){while(true){bool uh=W&&g()%2;Ex e;if(uh)e=draw(g,3+more+g()%3,ar,.5,false);else e=more?draw(g,8+g()%7,0,.5,false):draw(g,4+g()%5,0,.5,false);if(uh&&!cnt(e,100))continue;if(!uh&&!cnt(e,10))continue;F f;for(int x=0;x<P;x++)f[x]=ev(e,x,0,phi,H);if(line(f)||seen.count(f))continue;seen.insert(f);V.push_back(f);return;}};
  for(int i=0;i<10;i++)task(g,T,0);for(int i=0;i<20;i++)task(g,X,2);array<int,31>o;for(int i=0;i<P;i++)o[i]=i;shuffle(o.begin(),o.end(),g);while((int)X.size()<hz)task(g2,X,2);X.resize(hz);
  auto arm=[&](const char*n,const vector<const List*>&ls,ll u,double cp,double cf,const char*note=""){Index I(ls,o,K,cp,cf);int in=0,ok=0,wr=0;vector<Back*>q;for(auto&x:X)if(I.has(x))in++;else{q.push_back(new Back(I,x));}ll left=B-u;vector<Back*>live;for(auto b:q)if(!b->ok)live.push_back(b);while(left>0&&!live.empty()){vector<Back*>nx;for(auto b:live){for(int i=0;i<200&&left>0&&!b->ok;i++){b->step();left--;}if(!b->ok)nx.push_back(b);}live=nx;}for(auto b:q){ok+=b->ok;wr+=b->wrong;delete b;}printf("%d %d %s ok %d listed %d of %d used %lld lists %lld entries %zu wrong %d %s\n",W,fd,n,in+ok,in,hz,B-left,u,I.fs.size(),wr,note);};
  {List l=build(Lp,Bl);arm("plain",{&l},l.used,4,4);}
  auto learn=[&](const vector<F>&T,const char*nm,int which){ // which: 1 all arms, 0 helper only
   List E=build(Lp,B*2/5);vector<int>tr;vector<ll>old(10,E.used);for(int i=0;i<10;i++){int k=E.find(T[i]);if(k>=0){tr.push_back(k);old[i]=E.e[k].pos;}}
   Lang Lo=Lp;{double n[4]={1,1,1,1};function<void(int)>go=[&](int r){const Ent&e=E.e[r];n[e.op==0?0:e.op==1?1:e.op==2?2:3]++;if(e.op>=2){go(e.a);if(e.op==2)go(e.b);}};for(int t:tr)go(t);double z=n[0]+n[1]+n[2]+n[3];for(int i=0;i<4;i++)Lo.pr[i]=n[i]/z;}
   auto cost=[&](Lang L){L.price();return pair<double,double>(L.cp,L.co[0]);};auto pc=cost(Lo);
   if(which){{List l=build(Lo,Bl-E.used);arm("order",{&l,&E},E.used+l.used,pc.first,pc.second);}
    Rich r;double n[5][4],z[P];for(auto&a:n)for(double&x:a)x=.5;for(double&x:z)x=.2;auto kd=[&](int r){int p=E.e[r].op;return p==0?0:p==1?1:p==2?2:3;};function<void(int,int)>go=[&](int r,int up){int k=kd(r);n[up][k]++;if(k==1)z[E.e[r].a]++;if(k==3)go(E.e[r].a,3);if(k==2){go(E.e[r].a,2);go(E.e[r].b,2);}};for(int t:tr)go(t,4);double zs=0;for(double x:z)zs+=x;for(int k=0;k<P;k++)r.num[k]=hb(z[k]/zs);for(int a=0;a<5;a++){double s=0;for(double x:n[a])s+=x;for(int k=0;k<4;k++)r.c[a][k]=hb(n[a][k]/s);}
    List l=buildr(r,Bl-E.used);arm("rich",{&l,&E},E.used+l.used,pc.first,pc.second);}
   ll ub=E.used;vector<Cand>C=cands(E,tr,ub);auto pick=[&](bool one,ll&u){double bh=-1e9;int bi=-1;for(size_t i=0;i<C.size()&&u+3*c<B*3/5;i++)if(!one||C[i].ar==1){double h=hits(with(Lo,C[i]),3*c,T,u,old);if(h>bh){bh=h;bi=i;}}return bi;};
   ll u=ub;int bi=pick(false,u);if(bi<0){List l=build(Lo,Bl-E.used);vector<const char*>nn={nm};if(which)nn={nm,"cached","uncached","part"};for(auto x:nn)arm(x,{&l,&E},E.used+l.used,pc.first,pc.second,"none");return;}
   Lang L=with(Lo,C[bi]);char note[200];int same=0;{G Hs;for(int x=0;x<P;x++)for(int y=0;y<P;y++)Hs[x*P+y]=H[y*P+x];for(auto&k:C)same|=k.ar==2&&(k.two==H||k.two==Hs);}snprintf(note,200,"arity %d words %d h_among %d h_chosen %d",C[bi].ar,C[bi].words,same,(int)(C[bi].ar==2&&(C[bi].two==H)));auto pl=cost(L);
   Body bd=findbody(E,tr,C[bi]);{List l=build(L,Bl-u);arm(nm,{&l,&E},u+l.used,pl.first,pl.second,note);}if(!which)return;
   for(int m=1;m<=2;m++){Bill bl;bl.mode=m;bl.b=&bd;List l=build2(L,Bl-u,bl);arm(m==1?"cached":"uncached",{&l,&E},u+l.used,pl.first,pl.second);}
   {ll v=ub;int bj=pick(true,v);Lang M=bj<0?Lo:with(Lo,C[bj]);List l=build(M,Bl-v);auto pm=cost(M);arm("part",{&l,&E},v+l.used,pm.first,pm.second);}};
  learn(T,"helper",1);if(W){R g3(99999989ull+fd*17ull+W);G H1=H;H=helper(g3);vector<F>T2;for(int i=0;i<10;i++)task(g3,T2,0);H=H1;learn(T2,"foreign",0);}
  fflush(stdout);}}
