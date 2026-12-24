// BOOT2, repaired toy: does the found strategy (join) make inventing the next strategies cheaper? ./boot2 WORDS OUTER SEED REPEATS   OUTER = number of f around the formula, -1 = random
// Shape kept from the earlier find by EVERY arm: for a,b: M[a,K(a,b)]<-b ; for y: C[y]<-y ; for x: propose (x,C[M[x,E(t,x)]]). To invent: the pair K (written), E (read; must use t; may undo f with a table F[f(a)]<-a).
// Screen for EVERY arm: K and E must agree on one solved example at 4 places. PROBLEM is not a word.
// Arms: gap = E is t, list K. pairs = all pairs K x E. merge = as gap, halves that agree at the 4 places listed once. join = the program found by listing, run unchanged on PROBLEM "is equal".
// Bill: 4 per new half (parts are kept), 1 per place compared, everything the join program does, every full test.
#define NOMAIN
#include "flat.cpp"
#include <set>
int main(int ac,char**av){int n=atoi(av[1]),outer=atoi(av[2]);R r(atoi(av[3]));int rep=atoi(av[4]);Lib B=lib(max(3,outer>=0?n-outer:n),false),K1=lib(1,false);
 Bank*ba=new Bank(bank({1},{},1)),*bb=new Bank(bank({1,2},{},3)),*be=new Bank(bank({0,1},{{2,1}},3));auto fi=[&](Bank*b,int op,int x,int y,int tab){for(int i=0;i<(int)b->e.size();i++){auto&e=b->e[i];if(e.op==op&&(op<3||(b->e[e.a].op==x&&b->e[e.b].op==y&&e.tab==tab)))return i;}return -1;};
 Pg J{};J.ns=2;J.s[0]={3,fi(ba,1,0,0,0),0,0,ba};J.s[1]={2,fi(bb,1,0,0,0),fi(bb,5,1,2,0),1,bb};J.end=1;J.e1=fi(be,7,1,0,1);J.t1=0;J.eb=be;
 for(int z=0;z<rep;z++){int n0=outer>=0?n-outer:n;World w;w.d=domain(r,1);w.B=B;int sp;while(true){sp=B.st[n0]+r()%(B.st[n0+1]-B.st[n0]);if(!uses(B,sp,0)||!uses(B,sp,1))continue;if(outer>=0&&B.e[sp].op==2)continue;bool inj=true;for(int a=0;a<P&&inj;a++){U m=0;for(int b=0;b<P;b++){ll u=0;bool ok=true;World&q=w;m|=1u<<ev(q,B,sp,a,b,nullptr,ok,u);}inj=__builtin_popcount(m)==P;}if(inj)break;} // one answer per question
  Lib Bs=B;for(int i=0;i<max(0,outer);i++){Bs.e.push_back({2,i?(int)Bs.e.size()-1:sp,0,0});sp=Bs.e.size()-1;}w.B=Bs;w.K=w.E=K1;w.spec=sp;
  for(int i=0;i<200;i++){V v;for(auto&x:v)x=r()%P;w.L.push_back(v);}{ll u=0;bool ok=true;for(int i=0;i<4;i++)w.T.push_back(evv(w,Bs,sp,w.L[r()%200],w.L[r()%200],nullptr,ok,u));}
  uint8_t F[P];for(int i=0;i<P;i++)F[w.d.f[i]]=i;V sa,sb;for(int q=0;q<4;q++){sa[q]=r()%P;sb[q]=r()%P;}ll zz=0;bool ok=true;V st=evv(w,Bs,sp,sa,sb,nullptr,ok,zz);
  // halves with their values at the 4 places; made size by size, parts reused
  struct Hf{int op,a,b,n;bool t;V s;};struct Ls{vector<Hf>h;vector<int>st{0};bool rd;};
  auto grow=[&](Ls&l,ll&u,bool merge){int k=l.st.size();set<V>seen;if(merge)for(auto&x:l.h)seen.insert(x.s);auto add=[&](Hf x){u+=4;if(merge){u+=4;if(!seen.insert(x.s).second)return;}l.h.push_back(x);};if(k==1){if(l.rd){add({0,0,0,1,true,st});add({1,0,0,1,false,sa});}else{add({1,0,0,1,false,sa});add({2,0,0,1,false,sb});}}
   else{for(int i=l.st[k-2];i<l.st[k-1];i++){Hf e=l.h[i];V v;for(int q=0;q<4;q++)v[q]=w.d.f[e.s[q]];add({3,i,0,k,e.t,v});if(l.rd){for(int q=0;q<4;q++)v[q]=F[e.s[q]];add({6,i,0,k,e.t,v});}}
    for(int p=1;p<k-1;p++)for(int i=l.st[p-1];i<l.st[p];i++)for(int j=l.st[k-2-p];j<l.st[k-1-p];j++){V v;for(int q=0;q<4;q++)v[q]=w.d.g[l.h[i].s[q]][l.h[j].s[q]];add({4,i,j,k,l.h[i].t||l.h[j].t,v});}}l.st.push_back(l.h.size());};
  auto val=[&](auto&self,const Ls&l,int i,int p,int q)->int{auto&e=l.h[i];if(e.op<3)return e.op==0?p:e.op==1?(l.rd?q:p):q;int x=self(self,l,e.a,p,q);if(e.op==3)return w.d.f[x];if(e.op==6)return F[x];return w.d.g[x][self(self,l,e.b,p,q)];};
  auto str2=[&](auto&self,const Ls&l,int i)->string{auto&e=l.h[i];if(e.op<3)return e.op==0?"t":e.op==1?(l.rd?"x":"a"):"b";string s=self(self,l,e.a);return e.op==3?"f("+s+")":e.op==6?"F["+s+"]":"g("+s+","+self(self,l,e.b)+")";};
  // full test: the strategy runs on 4 targets, everything charged
  string won;auto test=[&](const Ls&k,int i,const Ls&e,int j,ll&u){vector<U>M(P*P,0);for(int a=0;a<P;a++)for(int b=0;b<P;b++){M[a*P+val(val,k,i,a,b)]|=1u<<b;}u+=(ll)P*P*(k.h[i].n+1)+P*2;map<V,int>C;for(int y=0;y<200;y++)C[w.L[y]]=y;u+=800;for(auto&t:w.T){bool h=false;for(int x=0;x<200&&!h;x++){V v;U m[4];bool any=true;u+=4*e.h[j].n+4;for(int q=0;q<4;q++){m[q]=M[w.L[x][q]*P+val(val,e,j,t[q],w.L[x][q])];if(__builtin_popcount(m[q])!=1)any=false;else v[q]=__builtin_ctz(m[q]);}if(!any)continue;u+=4;auto it=C.find(v);if(it==C.end())continue;bool k2=true;ll c=0;h=evv(w,Bs,sp,w.L[x],w.L[it->second],nullptr,k2,c)==t;u+=4*c;}if(!h)return false;}won="K="+str2(str2,k,i)+" E="+str2(str2,e,j);return true;};
  const ll LIM=400000000;ll sg[4]={0},sj[4]={0},st_[4]={0};int nt[4]={0};size_t ks[4]={0},es_[4]={0};ll bill[4];string how[4];const char*nm[4]={"gap","pairs","merge","join"};
  for(int arm=0;arm<4;arm++){ll u=0;ll tb=0;auto T0=[&](const Ls&k,int i,const Ls&e,int j,ll&u){ll a=u;bool r=test(k,i,e,j,u);tb+=u-a;nt[arm]++;return r;};Ls k,e;k.rd=false;e.rd=true;bool d=false;won="none";
   if(arm==0||arm==2){grow(e,u,false);while(!d&&u<LIM&&(int)k.st.size()<=n){size_t z=k.h.size();grow(k,u,arm==2);for(size_t i=z;i<k.h.size()&&!d;i++){u+=1;if(k.h[i].s==st)d=T0(k,i,e,0,u);}}}
   else{grow(k,u,false);grow(e,u,false);set<pair<int,int>>tried;while(!d&&u<LIM&&((int)k.st.size()<=n||(int)e.st.size()<=n)){vector<pair<int,int>>m;
     if(arm==1){for(int i=0;i<(int)k.h.size();i++)for(int j=0;j<(int)e.h.size();j++)if(e.h[j].t&&!tried.count({i,j})){u+=1;tried.size();if(k.h[i].s==e.h[j].s)m.push_back({i,j});}}
     else{World q;q.d=w.d;for(int i=0;i<P;i++)for(int j=0;j<P;j++)q.d.g[i][j]=i==j;q.B=B;q.K=q.E=K1;for(int i=B.st[3];i<B.st[4];i++)if(str(B,i,"x","y")=="g(x,y)")q.spec=i;vector<int>id;for(int j=0;j<(int)e.h.size();j++)if(e.h[j].t){id.push_back(j);q.L.push_back(e.h[j].s);}YL.clear();for(auto&x:k.h)YL.push_back(x.s);q.T={V{1,1,1,1}};vector<pair<int,int>>a;ALL=&a;Run g(q,true,1ll<<60);g.go(J);u+=g.u;sj[arm]+=g.u;ALL=nullptr;YL.clear();for(auto&x:a)m.push_back({x.second,id[x.first]});}
     sort(m.begin(),m.end(),[&](auto&a,auto&b){return k.h[a.first].n+e.h[a.second].n<k.h[b.first].n+e.h[b.second].n;});for(auto&x:m)if(!d&&tried.insert(x).second)d=T0(k,x.first,e,x.second,u);
     if(d)break;if(k.h.size()<=e.h.size()&&(int)k.st.size()<=n)grow(k,u,false);else grow(e,u,false);if(k.h.size()*e.h.size()>400000000ull&&arm==1)break;}}
   bill[arm]=d?u:-u;st_[arm]=tb;ks[arm]=k.h.size();es_[arm]=e.h.size();how[arm]=won;}
  printf("RUN words %d outer %d %s |",n,outer,str(Bs,sp,"x","y").c_str());for(int a=0;a<4;a++)printf(" %s %lld",nm[a],bill[a]);printf(" | join %s\n",how[3].c_str());
  {R r2(987654321ull+1000*atoi(av[3])+z);V a2,b2;for(int q=0;q<4;q++){a2[q]=r2()%P;b2[q]=r2()%P;}ll z2=0;bool ok2=true;V s2=evv(w,Bs,sp,a2,b2,nullptr,ok2,z2);
  // second solved example, only for matches, charged by words and places
  auto two=[&](const Ls&k,int i,const Ls&e,int j,ll&u){for(int q=0;q<4;q++){u+=k.h[i].n+e.h[j].n+1;if(val(val,k,i,a2[q],b2[q])!=val(val,e,j,s2[q],a2[q]))return false;}return true;};
  auto chain=[&](Ls&e,ll&u){e.h.push_back({0,0,0,1,true,st});u+=4;e.st.push_back(1);for(int i=1;i<n;i++){V v;for(int q=0;q<4;q++)v[q]=F[e.h[i-1].s[q]];e.h.push_back({6,i-1,0,i+1,true,v});u+=4;e.st.push_back(i+1);}};
  auto runJ=[&](const Ls&k,const Ls&e,ll&u){World q;q.d=w.d;for(int i=0;i<P;i++)for(int j=0;j<P;j++)q.d.g[i][j]=i==j;q.B=B;q.K=q.E=K1;for(int i=B.st[3];i<B.st[4];i++)if(str(B,i,"x","y")=="g(x,y)")q.spec=i;vector<int>id;for(int j=0;j<(int)e.h.size();j++)if(e.h[j].t){id.push_back(j);q.L.push_back(e.h[j].s);}YL.clear();for(auto&x:k.h)YL.push_back(x.s);q.T={V{1,1,1,1}};vector<pair<int,int>>a,m;ALL=&a;Run g(q,true,1ll<<60);g.go(J);u+=g.u;ALL=nullptr;YL.clear();for(auto&x:a)m.push_back({x.second,id[x.first]});return m;};
  auto runH=[&](const Ls&k,const Ls&e,ll&u){unordered_map<V,vector<int>,H4>t;for(int i=0;i<(int)k.h.size();i++){t[k.h[i].s].push_back(i);u+=4;}vector<pair<int,int>>m;for(int j=0;j<(int)e.h.size();j++)if(e.h[j].t){u+=4;auto it=t.find(e.h[j].s);if(it!=t.end())for(int i:it->second){u+=4;m.push_back({i,j});}}return m;};
  printf("X words %d outer %d",n,outer);printf(" gap %lld join %lld joinruns %lld jointests %lld njt %d K %zu E %zu",bill[0],bill[3],sj[3],st_[3],nt[3],ks[3],es_[3]);
  // peel (scan / index), one or two examples. gap2 = gap with second example
  for(int two2=0;two2<2;two2++)for(int mode=0;mode<3;mode++){ll u=mode==2?0:2*P;Ls k,e;k.rd=false;e.rd=true;chain(e,u);if(mode==2){u=4;}bool d=false;while(!d&&u<LIM&&(int)k.st.size()<=n){size_t z0=k.h.size();grow(k,u,false);for(size_t i=z0;i<k.h.size()&&!d;i++){if(mode==1)u+=1;int top=mode==2?1:n;for(int j=0;j<top&&!d;j++){int c=0;while(c<4&&k.h[i].s[c]==e.h[j].s[c])c++;if(mode==0||mode==2)u+=min(4,c+1);else if(c)u+=min(4,c+1);if(c<4)continue;if(two2&&!two(k,i,e,j,u))continue;d=test(k,i,e,j,u);}}}
   const char*nn[3]={"peelscan","peelidx","gapfull"};printf(" %s%d %lld",nn[mode],two2+1,d?u:-u);}
  // joins: mode 0 hash, same sets and growth; 1 found program + 2nd example; 2 found program, lazy E, 1 example; 3 lazy E + 2nd example; 4 found program on the chain; 5 chain + 2nd example; 6 hash lazy 2 examples
  const char*jn[7]={"hash1","join2","lazy1","lazy2","jchain1","jchain2","hashlazy2"};
  for(int mode=0;mode<7;mode++){bool ch=mode==4||mode==5,lz=mode==2||mode==3||mode==6,t2=mode==1||mode==3||mode==5||mode==6,ha=mode==0||mode==6;ll u=ch?2*P:0;Ls k,e;k.rd=false;e.rd=true;grow(k,u,false);if(ch)chain(e,u);else grow(e,u,false);bool d=false;set<pair<int,int>>tried;
   while(!d&&u<LIM&&(ch||(int)k.st.size()<=n||(int)e.st.size()<=n)){auto m=ha?runH(k,e,u):runJ(k,e,u);stable_sort(m.begin(),m.end(),[&](auto&a,auto&b){return k.h[a.first].n+e.h[a.second].n<k.h[b.first].n+e.h[b.second].n;});for(auto&x:m)if(!d&&tried.insert(x).second){if(t2&&!two(k,x.first,e,x.second,u))continue;d=test(k,x.first,e,x.second,u);}
    if(d)break;bool gk;if(ch){if((int)k.st.size()>n)break;gk=true;}else if(!lz)gk=k.h.size()<=e.h.size()&&(int)k.st.size()<=n;else{int c=e.st.size();double last=e.st[c-1]-e.st[c-2],prev=c>2?e.st[c-2]-e.st[c-3]:1;double nx=last*max(3.0,last/prev);gk=(int)k.st.size()<=n&&e.h.size()+nx>k.h.size();}
    if(gk)grow(k,u,false);else grow(e,u,false);}
   printf(" %s %lld",jn[mode],d?u:-u);}
  printf("\n");}
  fflush(stdout);}}
