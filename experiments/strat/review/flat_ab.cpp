// FLAT: strategies as small programs in which the meeting of two ends is NOT given. ./flat N TARGETS SEED SMAX APPEND [NEWWORLDS]
// Statements (at most 3): for a[,b] over single values: T[key(s)]<-a|b ; for x[,y] over the N functions: T[key]<-x|(x,y) ; last: propose. Members: all pairs; table of all pairs; both ends.
// Words: f, g, PROBLEM (forwards only), reading a table made earlier. A table keeps the last entry (APPEND 0) or all entries (APPEND 1).
// Optional: SMIN PART PARTS split the sizes into independent parts; each part then starts from the price of all pairs.
// Every strategy first has to solve a warm-up problem (12 functions, 3 targets); that is charged too.
// Optional last argument TIES: list every strategy that solves everything for at most that price.
// Bill: 1 per word applied to one place, 1 per table write or read of one place; functions have 4 places; every proposal is checked by running PROBLEM forwards. No inverse, no "backwards".
#include "strat.cpp"
typedef uint32_t U;bool SW=true;vector<pair<int,int>>*ALL=nullptr; /* if set, every checked pair is kept and the search goes on */ vector<V>YL; // SW: may PROBLEM be used as a word? YL: a separate list for the second item, empty = the same list
struct N1{int op,a,b;};                       // op 0 t, 1 a/x, 2 b/y, 3 f, 4 g, 5 PROBLEM, 6 read 1-key table a? (tab in c)
struct Node{int op,a,b,tab,n,m;};
struct Bank{vector<Node>e;vector<vector<int>>by;};  // by[size]
Bank bank(vector<int>leaves,vector<pair<int,int>>tabs,int mx){Bank k;k.by.resize(mx+1);auto add=[&](Node x){k.by[x.n].push_back(k.e.size());k.e.push_back(x);};if(mx<1)return k;for(int l:leaves)add({l,0,0,0,1,1<<l});
 for(int n=2;n<=mx;n++){for(size_t z=0;z<k.by[n-1].size();z++){int i=k.by[n-1][z];int m=k.e[i].m;add({3,i,0,0,n,m});for(auto&t:tabs)if(t.first==1)add({6,i,0,t.second,n,m|8<<t.second});}
  for(int p=1;p<n-1;p++)for(int i:vector<int>(k.by[p]))for(int j:vector<int>(k.by[n-1-p])){int m=k.e[i].m|k.e[j].m;add({4,i,j,0,n,m});if(SW)add({5,i,j,0,n,m});for(auto&t:tabs)if(t.first==2)add({7,i,j,t.second,n,m|8<<t.second});}}return k;}
struct St{int kind,k1,k2,val;const Bank*bk;}; // kind 0 V1, 1 V2 one key, 2 V2 two keys, 3 L1, 4 L2
struct Pg{St s[2];int ns;int end,e1,e2,t1,t2,flip;const Bank*eb;int size;}; // end 0 all pairs, 1 x loop + item, 2 two items, 3 pair table
struct Run{const World&w;bool app;ll u=0,cap;vector<U>vt[2];int ar[2];unordered_map<V,vector<int>,H4>ct[2];Run(const World&W,bool A,ll c):w(W),app(A),cap(c){}
 U ev(const Bank&k,int i,U t,U a,U b){auto&e=k.e[i];if(e.op==0)return t;if(e.op==1)return a;if(e.op==2)return b;U x=ev(k,e.a,t,a,b),r=0;if(!x)return 0;if(e.op==3){while(x){int p=__builtin_ctz(x);x&=x-1;u++;r|=1u<<w.d.f[p];}return r;}if(e.op==6){while(x){int p=__builtin_ctz(x);x&=x-1;u++;r|=vt[e.tab][p];}return r;}
  U y=ev(k,e.b,t,a,b);while(x){int p=__builtin_ctz(x);x&=x-1;U z=y;while(z){int q=__builtin_ctz(z);z&=z-1;u++;if(e.op==4)r|=1u<<w.d.g[p][q];else if(e.op==5){ll zz=0;bool ok=true;r|=1u<<::ev(w,w.B,w.spec,p,q,nullptr,ok,zz);u+=zz-1;}else r|=vt[e.tab][p*P+q];}}return r;}
 template<class F>bool keys(const Bank&k,int i,const V*t,const V*a,const V*b,F fn){U s[4];for(int q=0;q<4;q++){s[q]=ev(k,i,t?1u<<(*t)[q]:0,a?1u<<(*a)[q]:0,b?1u<<(*b)[q]:0);if(!s[q])return false;}V v;for(U A=s[0];A;A&=A-1)for(U B=s[1];B;B&=B-1)for(U C=s[2];C;C&=C-1)for(U D=s[3];D;D&=D-1){v={(uint8_t)__builtin_ctz(A),(uint8_t)__builtin_ctz(B),(uint8_t)__builtin_ctz(C),(uint8_t)__builtin_ctz(D)};u+=4;if(fn(v))return true;if(u>cap)return false;}return false;}
 bool check(int x,int y,const V&t){bool ok=true;for(int q=0;q<4;q++){ll z=0;int r=::ev(w,w.B,w.spec,w.L[x][q],(YL.empty()?w.L:YL)[y][q],nullptr,ok,z);u+=z;if(r!=t[q])return false;}return true;}
 // solves all targets? stops at the first miss or above the cap
 int go(const Pg&p){int N=w.L.size();for(int i=0;i<p.ns;i++){auto&s=p.s[i];ct[i].clear();auto put=[&](U&c,int v){u++;if(app)c|=1u<<v;else c=1u<<v;};
   if(s.kind==0){vt[i].assign(P,0);for(int a=0;a<P;a++){U k=ev(*s.bk,s.k1,0,1u<<a,0);while(k){int z=__builtin_ctz(k);k&=k-1;put(vt[i][z],a);}}}
   else if(s.kind<=2){vt[i].assign(s.kind==1?P:P*P,0);for(int a=0;a<P;a++)for(int b=0;b<P;b++){U k=ev(*s.bk,s.k1,0,1u<<a,1u<<b);U l=s.kind==2?ev(*s.bk,s.k2,0,1u<<a,1u<<b):1;for(U A=k;A;A&=A-1)for(U B=l;B;B&=B-1)put(vt[i][s.kind==2?__builtin_ctz(A)*P+__builtin_ctz(B):__builtin_ctz(A)],s.val?b:a);}}
   else{auto st=[&](int id){return[&,id](const V&v){auto&c=ct[i][v];if(!app)c.clear();c.push_back(id);return false;};};const vector<V>&I=s.kind==3&&!YL.empty()&&p.end==1&&!p.flip?YL:w.L;for(int x=0;x<(int)I.size();x++){if(s.kind==3)keys(*s.bk,s.k1,nullptr,&I[x],nullptr,st(x));else for(int y=0;y<N;y++)keys(*s.bk,s.k1,nullptr,&w.L[x],&w.L[y],st(x*N+y));if(u>cap)return 0;}}
   if(u>cap)return 0;}
  int done=0;for(auto&t:w.T){bool h=false;if(p.end==0){for(int x=0;x<N&&!h&&u<=cap;x++)for(int y=0;y<N&&!h;y++)h=check(x,y,t);}
   else if(p.end==1){for(int x=0;x<N&&!h&&u<=cap;x++)h=keys(*p.eb,p.e1,&t,&w.L[x],nullptr,[&](const V&v){auto it=ct[p.t1].find(v);if(it==ct[p.t1].end())return false;for(int y:it->second)if(p.flip?check(y,x,t):check(x,y,t)){if(!ALL)return true;ALL->push_back({x,y});}return false;});}
   else if(p.end==3)h=keys(*p.eb,p.e1,&t,nullptr,nullptr,[&](const V&v){auto it=ct[p.t1].find(v);if(it==ct[p.t1].end())return false;for(int y:it->second)if(check(y/N,y%N,t))return true;return false;});
   else h=keys(*p.eb,p.e1,&t,nullptr,nullptr,[&](const V&v){auto it=ct[p.t1].find(v);if(it==ct[p.t1].end())return false;return keys(*p.eb,p.e2,&t,nullptr,nullptr,[&](const V&v2){auto i2=ct[p.t2].find(v2);if(i2==ct[p.t2].end())return false;for(int x:it->second)for(int y:i2->second)if(check(x,y,t))return true;return false;});});
   if(!h||u>cap)return done;done++;}return done;}};
string es(const Bank&k,int i,const char*a,const char*b){auto&e=k.e[i];if(e.op==0)return"t";if(e.op==1)return a;if(e.op==2)return b;string s=e.op==3?"f(":e.op==4?"g(":e.op==5?"PROBLEM(":string("T")+char('1'+e.tab)+"[";s+=es(k,e.a,a,b);if(e.op==4||e.op==5||e.op==7)s+=","+es(k,e.b,a,b);return s+(e.op>=6?"]":")");}
string show(const Pg&p){string r;for(int i=0;i<p.ns;i++){auto&s=p.s[i];string T=string("T")+char('1'+i);bool v=s.kind<=2;r+=s.kind==0?"for value a: ":v?"for values a,b: ":s.kind==3?"for function x: ":"for functions x,y: ";const char*A=v?"a":"x",*B=v?"b":"y";r+=T+"["+es(*s.bk,s.k1,A,B)+(s.kind==2?","+es(*s.bk,s.k2,A,B):"")+"]<-"+(s.kind==3?"x":s.kind==4?"(x,y)":s.val?"b":"a")+"; ";}
 if(p.end==0)return"for functions x,y: propose (x,y)";string C=string("T")+char('1'+p.t1)+"["+es(*p.eb,p.e1,"x","y")+"]";if(p.end==1)return r+"for function x: propose "+(p.flip?"("+C+",x)":"(x,"+C+")");if(p.end==3)return r+"propose "+C;return r+"propose ("+C+",T"+char('1'+p.t2)+"["+es(*p.eb,p.e2,"x","y")+"])";}
// calls fn for every program of exactly size S
map<string,Bank*>cache_;Bank*get(vector<int>l,vector<pair<int,int>>t,int mx){string k=to_string(mx)+":";for(int x:l)k+=char('0'+x);k+="|";for(auto&x:t){k+=char('0'+x.first);k+=char('0'+x.second);}auto&b=cache_[k];if(!b)b=new Bank(bank(l,t,mx));return b;}
template<class F>void each(int S,F fn){for(auto&x:cache_)delete x.second;cache_.clear();if(S==4){Pg p{};p.ns=0;p.end=0;p.size=4;fn(p);}
 int nk=5;for(int r=1;r<=2;r++)for(int c=0;c<(r==1?nk:nk*nk);c++){int kd[2]={c%nk,c/nk};const int MX=r==1?S-6:S-9;if(MX<1||(kd[0]<3&&(r==1||kd[1]<3)))continue;if(getenv("NOV")&&(kd[0]<3||(r==2&&kd[1]<3)))continue;if(getenv("NO2")&&(kd[0]==2||(r==2&&kd[1]==2)))continue;vector<pair<int,int>>vt;vector<int>it,pr;Pg p{};p.ns=r;p.size=S;auto rec=[&](auto&self,int i,int left,int used)->void{
   if(left<2)return;
   if(i==r){int full=((1<<r)-1)<<3;auto ends=[&](Bank*b,int need,int off,int kind,int t1,int flips){int n=left-off;if(n<1||n>MX)return;for(int e:b->by[n]){int m=b->e[e].m;if((m&need)!=need||((m|used|8<<t1)&full)!=full)continue;for(int f=0;f<flips;f++){Pg q=p;q.end=kind;q.e1=e;q.t1=t1;q.flip=f;q.eb=b;fn(q);}}};
     Bank*bt=get({0},vt,MX);Bank*bx=get({0,1},vt,MX);if(!getenv("NOE"))for(int t:it)ends(bx,1,3,1,t,2);for(int t:pr)ends(bt,1,1,3,t,1);
     for(int t:it)for(int s:it)for(int n1=1;n1<left-2;n1++){int n2=left-2-n1;if(n1>MX||n2>MX)continue;for(int e:bt->by[n1])for(int g:bt->by[n2]){int m=bt->e[e].m|bt->e[g].m|8<<t|8<<s|used;if((m&full)!=full)continue;Pg q=p;q.end=2;q.e1=e;q.e2=g;q.t1=t;q.t2=s;q.eb=bt;fn(q);}}
     return;}
   int k=kd[i];bool two=k==1||k==2||k==4;Bank*b=two?get({1,2},vt,MX):get({1},vt,MX);int need=two?6:2,off=k==0||k==3?2:k==4?4:3;auto vs=vt;if(k<=2)vt.push_back({k==2?2:1,i});if(k==3)it.push_back(i);if(k==4)pr.push_back(i);
   for(int n=1;n<=min(MX,left-off-2);n++){if(k==2){for(int n1=1;n1<n;n1++)for(int e:b->by[n1])for(int g:b->by[n-n1])if(((b->e[e].m|b->e[g].m)&6)==6)for(int v=0;v<2;v++){p.s[i]={k,e,g,v,b};self(self,i+1,left-off-n,used|((b->e[e].m|b->e[g].m)&~7));}}
     else for(int e:b->by[n])if((b->e[e].m&need)==need)for(int v=0;v<(k==1?2:1);v++){p.s[i]={k,e,0,v,b};self(self,i+1,left-off-n,used|(b->e[e].m&~7));}}
   vt=vs;if(k==3)it.pop_back();if(k==4)pr.pop_back();};rec(rec,0,S,0);}}
#ifndef NOMAIN
int spec(R&r,const Lib&B,int n){while(true){int i=B.st[n]+r()%(B.st[n+1]-B.st[n]);if(uses(B,i,0)&&uses(B,i,1))return i;}}
int main(int ac,char**av){if(getenv("NOP"))SW=false;int N=atoi(av[1]),T=atoi(av[2]);R r(atoi(av[3]));int smax=atoi(av[4]);bool app=atoi(av[5]);int nw=ac>6?atoi(av[6]):6;int smin=ac>7?atoi(av[7]):5,part=ac>8?atoi(av[8]):0,parts=ac>9?atoi(av[9]):1;Lib B=lib(7,false),K=lib(1,false);
 // practice: two worlds, never the additive one (it is symmetric); it is kept for later
 vector<World>W={make(r,1,K,K,B,spec(r,B,3),N,T),make(r,app?2:1,K,K,B,spec(r,B,4),N,T)};World tiny=W[1];tiny.L.resize(min(N,12));tiny.T.clear();{ll z=0;bool ok=true;for(int i=0;i<3;i++)tiny.T.push_back(evv(tiny,B,tiny.spec,tiny.L[(3*i)%tiny.L.size()],tiny.L[(5*i+1)%tiny.L.size()],nullptr,ok,z));}Pg all{};all.end=0;ll best=0;for(auto&w:W){Run q(w,app,1ll<<60);q.go(all);best+=q.u;}const ll ties=ac>10?atoll(av[10]):0;ll pairs=best,bill=best,tried=0;printf("N %d targets %d append %d seed %s | all pairs %lld\n",N,T,app,av[3],pairs);vector<Pg>stairs;
 for(int s=smin;s<=smax;s++){ll c=0;each(s,[&](const Pg&p){c++;if(c%parts!=part)return;{Run q(tiny,app,40000);int d=q.go(p);bill+=min(q.u,40000ll);if(d<3)return;}ll u=0;for(auto&w:W){Run q(w,app,ties>0?ties-u:best-u);int d=q.go(p);u+=q.u;if(ties>0&&d==T&&u<=ties&&&w==&W.back()){printf("  TIE %lld %s\n",u,show(p).c_str());return;}if(d<T||(ties>0?u>ties:u>=best)){bill+=min(u,best);return;}}if(ties>0)return;bill+=u;best=u;{Pg q=p;q.eb=new Bank(*p.eb);for(int i=0;i<q.ns;i++)q.s[i].bk=new Bank(*p.s[i].bk);stairs.push_back(q);}printf("  size %d, strategy no. %lld, bill so far %.1fM, costs %lld (%.3f of all pairs): %s\n",s,tried+c,bill/1e6,u,(double)u/pairs,show(p).c_str());fflush(stdout);});tried+=c;printf("size %d: %lld strategies\n",s,c);fflush(stdout);}
 if(stairs.empty())return 0;Pg win=stairs.back();for(int kind=0;kind<3;kind++)for(int n:{3,5,7}){int s=0,t=0;ll u=0,b=0;for(int z=0;z<nw;z++){World w=make(r,kind,K,K,B,spec(r,B,n),N,T);Run q(w,app,1ll<<60);vector<V>ts=w.T;Run a(w,app,1ll<<60);a.go(all);b+=a.u;World v=w;for(auto&x:ts){v.T={x};}
    Run g(w,app,1ll<<60);int d=g.go(win);s+=d;t+=T;u+=g.u;}printf("  new worlds, kind %d, formula %d words: solved before the first miss %d of %d, cost %.3f of all pairs\n",kind,n,s,t,(double)u/b);}
}
#endif
