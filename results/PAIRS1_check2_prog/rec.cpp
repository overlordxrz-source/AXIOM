// Independent recount for PAIRS1 (second check).  Own enumeration, own evaluator, exact comparison.  Refuses to label anything over the wide items.
//  rec list  dev|wide OUT            classes of loops (exact partitions of the lists of LO..G items), exploding programs, class facts.  No labels.
//  rec comp  dev|wide OUT            companions, near copies, groups
//  rec part  dev|wide PROGFILE OUT   128-bit fingerprint of the partition (lists 3..G) of every program text in PROGFILE
//  rec label dev PROGS COMPS W P OUT brute force: every companion, every pair, short and long pieces
//  rec given dev|wide ANSWERS COMPS W OUT   the same for ready-made answer vectors (hand-made or planted, no loops)
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std; typedef __int128 I; typedef unsigned long long u64;
struct V{bool none;I v;}; static const V NONE{true,0};
struct LT{bool operator()(const V&a,const V&b)const{return a.none!=b.none?a.none:(!a.none&&a.v<b.v);}};
static bool same(const V&a,const V&b){return a.none==b.none&&(a.none||a.v==b.v);}
enum Op{oAdd,oMax,oMin,oEls,oMul,oEq}; static const char*OPN[]={"add","max","min","els","mul","eq"};
static V word(Op o,const V&a,const V&b){
  if(o==oEq)return {false,(I)(same(a,b)?1:0)};
  if(o==oAdd||o==oMul){if(a.none||b.none)return NONE;return {false,o==oAdd?a.v+b.v:a.v*b.v};}
  if(a.none)return b; if(b.none)return a;
  if(o==oEls)return a; if(o==oMax)return a.v<b.v?b:a; return b.v<a.v?b:a;}
// trees: 0..5 leaves v x 0 1 none h; others in a pool
struct Node{int op,l,r;}; static vector<Node>pool(6);
static V eval(int t,const V*L){if(t<6)return L[t];const Node&n=pool[t];V a=n.l<6?L[n.l]:eval(n.l,L),b=n.r<6?L[n.r]:eval(n.r,L);return word((Op)n.op,a,b);}
static bool hasH(int t){return t<6?t==5:hasH(pool[t].l)||hasH(pool[t].r);}
static string txt(int t,char me='v'){static const char*N[]={"v","x","0","1","none","h"};if(t==0)return string(1,me);if(t<6)return N[t];return string(OPN[pool[t].op])+"("+txt(pool[t].l,me)+","+txt(pool[t].r,me)+")";}
static int mk(int op,int l,int r){pool.push_back({op,l,r});return pool.size()-1;}
static vector<int> trees(const vector<int>&leaves,const vector<int>&ops,int most){vector<int>t0=leaves,all=leaves,t1;for(int a:t0)for(int b:t0)for(int o:ops)if(most>0)t1.push_back(mk(o,a,b));all.insert(all.end(),t1.begin(),t1.end());if(most>1){for(int o:ops)for(int a:t1)for(int b:t0){all.push_back(mk(o,a,b));all.push_back(mk(o,b,a));}}return all;}
struct Prog{int h;V h0;int a;V a0;}; // h<0: no helper.  the answer reads the helper as it was before the item
static string stx(const V&a){return a.none?"none":a.v==0?"0":"1";}
static string ptx(const Prog&p){string s;if(p.h>=0)s="h="+stx(p.h0)+"; h<-"+txt(p.h,'h')+" | ";return s+"v="+stx(p.a0)+"; v<-"+txt(p.a);}
struct St{V a,h;}; static vector<int>IT; static int K;
static bool NEWH=false;
static inline void go(const Prog&p,St&s,int x){V X{false,(I)x};V L[6]={s.a,X,{false,0},{false,1},NONE,s.h};V nh=s.h;if(p.h>=0){V M[6]={s.h,X,{false,0},{false,1},NONE,NONE};nh=eval(p.h,M);if(NEWH)L[5]=nh;}s.a=eval(p.a,L);s.h=nh;}
// parser
static int parse(const string&s,size_t&i){size_t j=i;while(j<s.size()&&isalnum(s[j]))j++;string w=s.substr(i,j-i);i=j;if(i<s.size()&&s[i]=='('){i++;int a=parse(s,i);assert(s[i]==',');i++;int b=parse(s,i);assert(s[i]==')');i++;for(int o=0;o<6;o++)if(w==OPN[o])return mk(o,a,b);abort();}
  if(w=="v")return 0;if(w=="x")return 1;if(w=="0")return 2;if(w=="1")return 3;if(w=="none")return 4;if(w=="h")return 5;fprintf(stderr,"word %s\n",w.c_str());abort();}
static V pst(const string&s){return s=="none"?NONE:V{false,(I)atoi(s.c_str())};}
static Prog pprog(const string&s){Prog p{-1,NONE,0,NONE};string b=s;size_t q=s.find(" | ");if(q!=string::npos){string a=s.substr(0,q);b=s.substr(q+3);size_t z=a.find("; h<-");p.h0=pst(a.substr(2,z-2));string e=a.substr(z+5);for(size_t k=0;k<e.size();k++)if(e[k]=='h')e[k]='v';size_t i=0;p.h=parse(e,i);}size_t z=b.find("; v<-");p.a0=pst(b.substr(2,z-2));size_t i=0;string e=b.substr(z+5);p.a=parse(e,i);return p;}
// lists 0..D, shorter first, first item most significant
struct Lists{int D;vector<long>st;vector<int>par,sym,len;Lists(int d):D(d){st={0};long q=1;for(int i=0;i<=d+1;i++){st.push_back(st.back()+q);q*=K;}long S=st[D+1];par.assign(S,-1);sym.assign(S,0);len.assign(S,0);for(int l=1;l<=D;l++)for(long i=st[l];i<st[l+1];i++){long r=i-st[l];par[i]=st[l-1]+r/K;sym[i]=IT[r%K];len[i]=l;}}};
struct FP{u64 a,b;bool operator<(const FP&o)const{return a!=o.a?a<o.a:b<o.b;}bool operator==(const FP&o)const{return a==o.a&&b==o.b;}};
struct FPh{size_t operator()(const FP&f)const{return f.a^(f.b*0x9E3779B97F4A7C15ull);}};
static FP fp(const vector<int>&r){u64 a=0x243F6A8885A308D3ull,b=0x13198A2E03707344ull;for(int x:r){a=(a^(u64)(x+1))*0xFF51AFD7ED558CCDull;a^=a>>32;b=(b+(u64)(x+7))*0xC4CEB9FE1A85EC53ull;b^=b>>29;}return {a,b};}
// first-seen names of values of small size
static vector<int>tb,ts;static int tn=0;static const int LIMV=1000000;
static void nameStart(){if(tb.empty()){tb.resize(2*LIMV+2);ts.assign(2*LIMV+2,0);}tn++;}
static int slot(const V&v){return v.none?2*LIMV+1:(int)(v.v+LIMV);}
static bool bigv(const V&v,I c){return !v.none&&(v.v>c||v.v<-c);}
struct Fam{vector<int>items,ops;int G,base;};
static Fam fam(const string&n){if(n=="dev")return {{0,1},{oAdd,oMul,oMax,oEq},8,8};if(n=="wide")return {{-1,0,1,2},{oAdd,oMax,oMin,oEls,oMul,oEq},6,5};abort();}
static vector<vector<int>> readLists(const char*f){ifstream in(f);string l;vector<vector<int>>r;while(getline(in,l)){istringstream s(l);vector<int>w;int x;while(s>>x)w.push_back(x);r.push_back(w);}return r;}
static vector<string> readLines(const char*f){ifstream in(f);string l;vector<string>r;while(getline(in,l))r.push_back(l);return r;}
static vector<int> names(const vector<V>&b,long from,long to){map<pair<bool,I>,int>m;vector<int>r;r.reserve(to-from);for(long i=from;i<to;i++)r.push_back(m.emplace(make_pair(b[i].none,b[i].v),(int)m.size()).first->second);return r;}
static vector<V> table(const Prog&p,const Lists&T){long S=T.st[T.D+1];vector<St>s(S);vector<V>r(S);s[0]={p.a0,p.h0};r[0]=p.a0;for(long i=1;i<S;i++){s[i]=s[T.par[i]];go(p,s[i],T.sym[i]);r[i]=s[i].a;}return r;}
// ---------- list
static int doList(const string&fn,const char*out){Fam F=fam(fn);IT=F.items;K=IT.size();Lists T(F.G);const long S=T.st[F.G+1],U0=T.st[3];const int n=S-U0;
  vector<int>free5={0,1,2,3,4},free6={0,1,2,3,4,5};auto hf=trees(free5,F.ops,2);auto h1=trees(free5,F.ops,1);auto at=trees(free6,F.ops,2);V st[3]={{false,0},{false,1},NONE};
  Lists T8(8);vector<Prog>H;{set<FP>seen;for(int t:h1)for(auto&s:st){Prog p{-1,NONE,t,s};auto b=table(p,T8);string k;vector<int>q;for(auto&v:b){assert(!bigv(v,LIMV));q.push_back(slot(v));}if(seen.insert(fp(q)).second)H.push_back({t,s,0,s});}}
  // helper-free: values on all lists, values on 3..G, partitions on 3..G (exact strings)
  unordered_set<string>fAll,f36,fPart;vector<vector<V>>fbig;long nf=0,nfbig=0;auto bytes=[](const vector<int>&q,size_t a,size_t b){return string((const char*)&q[a],(b-a)*4);};
  auto part=[&](const vector<int>&q){nameStart();static thread_local int dummy;(void)dummy;vector<int>r(n);int k=0;for(int i=0;i<n;i++){int z=q[U0+i];if(ts[z]!=tn){ts[z]=tn;tb[z]=k++;}r[i]=tb[z];}return r;};
  FILE*ff=fopen((string(out)+".freebig").c_str(),"w");for(int t:hf)for(auto&s:st){nf++;Prog p{-1,NONE,t,s};vector<int>q(S);bool big=false;vector<St>z(S);z[0]={s,NONE};q[0]=slot(s);for(long i=1;i<S;i++){z[i]=z[T.par[i]];go(p,z[i],T.sym[i]);if(bigv(z[i].a,LIMV)){big=true;break;}q[i]=slot(z[i].a);}if(big){nfbig++;fprintf(ff,"%s\n",ptx(p).c_str());continue;}fAll.insert(bytes(q,0,S));f36.insert(bytes(q,U0,S));auto r=part(q);fPart.insert(bytes(r,0,n));}fclose(ff);
  // extra lists: 500 of 7-8 items (or G+1..G+3), 500 of 9 to 45
  mt19937_64 R(4711);vector<vector<int>>X;for(int e=0;e<1000;e++){int l=e<500?F.G+1+R()%2:9+R()%37;vector<int>w(l);int kind=R()%4,m=IT[R()%K],m2=IT[R()%K];for(int&z:w)z=kind==0?IT[R()%K]:kind==1?(R()%6?m:IT[R()%K]):kind==2?(R()%2?m:m2):(R()%8?(R()%2?m:m2):IT[R()%K]);X.push_back(w);}
  struct Cl{string first;string r;long members;bool eqVal,eqPart;set<FP>later;bool sawBig;};unordered_map<FP,int,FPh>ix;vector<Cl>C;long tried=0,expl=0,sameFree=0,konst=0,col=0;FILE*fe=fopen((string(out)+".explode").c_str(),"w");vector<St>z(S);vector<int>q(S);unordered_set<string>old;
  auto uses=[&](int t){return hasH(t)&&t>=6;};
  for(auto&h:H)for(int t:at){if(!uses(t))continue;for(auto&s:st){tried++;Prog p{h.h,h.h0,t,s};z[0]={s,h.h0};q[0]=slot(s);bool big=false;for(long i=1;i<S;i++){z[i]=z[T.par[i]];go(p,z[i],T.sym[i]);if(bigv(z[i].a,LIMV)){big=true;break;}q[i]=slot(z[i].a);}
     if(big){expl++;fprintf(fe,"%s\n",ptx(p).c_str());continue;}if(fAll.count(bytes(q,0,S))){sameFree++;continue;}auto r=part(q);if(*max_element(r.begin(),r.end())==0){konst++;continue;}FP f=fp(r);string rb=bytes(r,0,n);auto it=ix.find(f);if(it==ix.end()){ix[f]=C.size();C.push_back({ptx(p),rb,0,false,fPart.count(rb)>0,{},false});it=ix.find(f);}Cl&c=C[it->second];if(c.r!=rb){col++;continue;}c.members++;if(f36.count(bytes(q,U0,S)))c.eqVal=true;
     // the same program on longer lists: names continued from the short ones.  Programs that pass 10^15 there are left out of this comparison
     map<pair<bool,I>,int>m;vector<int>e;for(int i=0;i<n;i++)if(m.size()<=(size_t)r[i]){int zz=q[U0+i];V v=zz==2*LIMV+1?NONE:V{false,(I)zz-LIMV};m.emplace(make_pair(v.none,v.v),r[i]);}bool b2=false;for(auto&w:X){St y{s,h.h0};for(int x:w){go(p,y,x);if(bigv(y.a,(I)1000000000000000ll)){b2=true;break;}}if(b2)break;e.push_back(m.emplace(make_pair(y.a.none,y.a.v),(int)m.size()).first->second);}if(!b2)c.later.insert(fp(e));else c.sawBig=true;}}
  fclose(fe);long a=0,b=0,both=0,parted=0;FILE*fo=fopen(out,"w");for(auto&c:C){a+=c.eqVal;b+=c.eqPart;both+=c.eqVal&&c.eqPart;parted+=c.later.size()>1;vector<int>r(n);memcpy(&r[0],c.r.data(),c.r.size());FP f=fp(r);fprintf(fo,"%016llx%016llx\t%ld\t%d\t%d\t%s\t%s\n",f.a,f.b,c.members,(int)c.eqVal,(int)c.eqPart,c.later.size()>1?"parts":"-",c.first.c_str());}fclose(fo);
  printf("%s: helpers %zu, programs tried %ld, explode %ld, values of a helper-free loop on all lists %ld, constant on 3..%d items %ld, fingerprint collisions %ld\nclasses (exact partition of the lists of 3..%d items) %zu\n  of them: some member has exactly the values of a helper-free loop on all lists of 3..%d items %ld | same partition as a helper-free loop %ld (both %ld)\n  classes whose members part on 1000 longer lists (members without huge numbers) %ld\nhelper-free programs %ld, exploding %ld\n",fn.c_str(),H.size(),tried,expl,sameFree,F.G,konst,col,F.G,C.size(),F.G,a,b,both,parted,nf,nfbig);return 0;}
// ---------- companions
static int doComp(const string&fn,const char*out){Fam F=fam(fn);IT=F.items;K=IT.size();int D=F.base+3;Lists T(D);long S=T.st[D+1],U0=T.st[3];int n=S-U0;int mx=0;for(int a:IT)mx=max(mx,abs(a));vector<int>l5={0,1,2,3,4};auto hf=trees(l5,F.ops,2);V st[3]={{false,0},{false,1},NONE};struct Co{string s;vector<int>r;};vector<Co>C;map<vector<int>,int>ix;long grow=0,kon=0,near=0;I largest=0;
  for(int t:hf)for(auto&s:st){Prog p{-1,NONE,t,s};set<V,LT>cur;cur.insert(s);bool g=false;I m128=0;for(int i=1;i<=128&&!g;i++){set<V,LT>nx;for(auto&a:cur)for(int x:IT){St y{a,NONE};go(p,y,x);if(!y.a.none){I z=y.a.v<0?-y.a.v:y.a.v;if(z>(I)4*mx*i&&z>(I)1000000){g=true;break;}if((i==64||i==128)&&z>(I)4*mx*i)g=true;m128=max(m128,z);}nx.insert(y.a);}cur=nx;}
    if(g){grow++;continue;}largest=max(largest,m128);auto b=table(p,T);auto r=names(b,U0,S);if(*max_element(r.begin(),r.end())==0){kon++;continue;}if(ix.emplace(r,(int)C.size()).second)C.push_back({ptx(p),r});}
  int c=C.size();vector<int>g(c);iota(g.begin(),g.end(),0);for(int a=0;a<c;a++)for(int b=a+1;b<c;b++){map<pair<int,int>,int>m;for(int i=0;i<n;i++)m[{C[a].r[i],C[b].r[i]}]++;map<int,int>ma,mb;for(auto&z:m){int&u=ma[z.first.first];u=max(u,z.second);int&w=mb[z.first.second];w=max(w,z.second);}long sa=0,sb=0;for(auto&z:ma)sa+=z.second;for(auto&z:mb)sb+=z.second;if(100*sa>=99*(long)n&&100*sb>=99*(long)n){near++;int x=g[a],y=g[b];for(int&z:g)if(z==max(x,y))z=min(x,y);}}
  set<int>gs(g.begin(),g.end());FILE*fo=fopen(out,"w");for(int a=0;a<c;a++){FP f=fp(C[a].r);fprintf(fo,"%016llx%016llx\t%d\t%s\n",f.a,f.b,g[a],C[a].s.c_str());}fclose(fo);printf("%s: helper-free programs that grow %ld, constant %ld, companions %d, largest value up to 128 items %lld, near copies %ld, groups %zu\n",fn.c_str(),grow,kon,c,(long long)largest,near,gs.size());return 0;}
static int doPart(const string&fn,const char*in,const char*out,int upto){Fam F=fam(fn);IT=F.items;K=IT.size();int D=upto?upto:F.G;Lists T(D);long S=T.st[D+1],U0=T.st[3];FILE*fo=fopen(out,"w");for(auto&l:readLines(in)){Prog p=pprog(l);auto r=names(table(p,T),U0,S);FP f=fp(r);fprintf(fo,"%016llx%016llx\t%s\t%s\n",f.a,f.b,l.c_str(),ptx(p)==l?"text ok":"TEXT DIFFERS");}fclose(fo);return 0;}
// ---------- brute force.  A thing (answer or companion): value names on short lists 0..S and on long lists (W: N pieces, then N with piece e behind or in front, e=1..8)
struct Thing{vector<int>s,l;};
struct Brute{Lists T;int base,N;long U0,U;vector<array<long,2>>dummy;vector<vector<long>>ext;Brute(int b,int n):T(b+3),base(b),N(n){U0=T.st[3];U=T.st[b+1];long k3=T.st[4]-T.st[3];ext.resize(U);auto dig=[&](long i){vector<int>d;while(i>0){d.push_back((i-T.st[T.len[i]])%K);i=T.par[i];}reverse(d.begin(),d.end());return d;};auto num=[&](const vector<int>&d){long c=0;for(int x:d)c=c*K+x;return T.st[d.size()]+c;};vector<vector<int>>e3;for(long i=0;i<k3;i++)e3.push_back(dig(T.st[3]+i));for(long u=U0;u<U;u++){auto d=dig(u);for(auto&e:e3){auto a=d;a.insert(a.end(),e.begin(),e.end());ext[u].push_back(num(a));auto c=e;c.insert(c.end(),d.begin(),d.end());ext[u].push_back(num(c));}}}
  // every two pieces with equal values must have equal values of the whole.  sorted groups, all members compared with the first
  bool enough(const vector<const Thing*>&Z,bool sh,bool lg){static vector<array<int,4>>k;size_t m=Z.size();for(int part=0;part<2;part++){if(part==0&&!sh)continue;if(part==1&&!lg)continue;long a=part?0:U0,b=part?N:U;k.clear();for(long u=a;u<b;u++){array<int,4>q={0,0,0,(int)u};for(size_t z=0;z<m;z++)q[z]=part?Z[z]->l[u]:Z[z]->s[u];k.push_back(q);}sort(k.begin(),k.end());for(size_t i=1,f=0;i<k.size();i++){if(k[i][0]!=k[f][0]||k[i][1]!=k[f][1]||k[i][2]!=k[f][2]){f=i;continue;}int u=k[i][3],w=k[f][3];for(auto*z:Z){if(part){for(int e=1;e<=8;e++)if(z->l[(size_t)N*e+u]!=z->l[(size_t)N*e+w])return false;}else for(size_t e=0;e<ext[u].size();e++)if(z->s[ext[u][e]]!=z->s[ext[w][e]])return false;}}}return true;}};
static Thing thing(const Prog&p,const Lists&T,const vector<vector<int>>&W,bool&big){Thing t;auto b=table(p,T);for(auto&v:b)if(bigv(v,(I)1000000000000ll))big=true;t.s=names(b,0,b.size());vector<V>l;for(auto&w:W){St y{p.a0,p.h0};for(int x:w){go(p,y,x);if(bigv(y.a,(I)1000000000000ll)){big=true;y.a.v=0;}}l.push_back(y.a);}t.l=names(l,0,l.size());return t;}
int main(int c,char**v){string m=v[1],f=v[2];if(getenv("NEWH"))NEWH=true;if(m=="list")return doList(f,v[3]);if(m=="comp")return doComp(f,v[3]);if(m=="part")return doPart(f,v[3],v[4],c>5?atoi(v[5]):0);
  Fam F=fam(f);IT=F.items;K=IT.size();
  if(m=="label"){if(f!="dev"||K>2){fprintf(stderr,"refused: no labels outside the development family\n");return 9;}auto pr=readLines(v[3]),co=readLines(v[4]);auto W=readLists(v[5]),P=readLists(v[6]);if(c>8)NEWH=atoi(v[8]);Brute B(F.base,W.size()/9);vector<Thing>C;for(auto&s:co){bool big=false;C.push_back(thing(pprog(s),B.T,W,big));if(big)fprintf(stderr,"companion big?? %s\n",s.c_str());}FILE*fo=fopen(v[7],"w");
    for(size_t i=0;i<pr.size();i++){Prog p=pprog(pr[i]);bool g=false;for(auto&w:P){St y{p.a0,p.h0};for(int x:w){go(p,y,x);if(bigv(y.a,(I)1000000000000ll)){g=true;break;}}if(g)break;}bool big=false;Thing t;if(!g)t=thing(p,B.T,W,big);int lab;vector<int>one;vector<pair<int,int>>two;if(g||big)lab=4;else if(B.enough({&t},1,1))lab=0;else{for(size_t a=0;a<C.size();a++)if(B.enough({&t,&C[a]},1,1))one.push_back(a);if(one.size())lab=1;else{for(size_t a=0;a<C.size();a++)for(size_t b=a+1;b<C.size();b++)if(B.enough({&t,&C[a],&C[b]},1,1))two.push_back({a,b});lab=two.size()?2:3;}}fprintf(fo,"L %zu %d%s %s |",i,lab,big?"b":"",pr[i].c_str());for(int a:one)fprintf(fo," %d",a);for(auto&q:two)fprintf(fo," %d,%d",q.first,q.second);fprintf(fo,"\n");}fclose(fo);return 0;}
  if(m=="given"){auto co=readLines(v[4]);auto W=readLists(v[5]);Brute B(F.base,W.size()/9);vector<Thing>C;for(auto&s:co){bool big=false;C.push_back(thing(pprog(s),B.T,W,big));}FILE*fi=fopen(v[3],"rb"),*fo=fopen(v[6],"w");long S=B.T.st[B.T.D+1];int hd;for(int i=0;fread(&hd,4,1,fi)==1;i++){Thing t;t.s.resize(S);t.l.resize(W.size());assert(fread(&t.s[0],4,S,fi)==(size_t)S&&fread(&t.l[0],4,W.size(),fi)==W.size());bool n0=B.enough({&t},1,1);vector<int>one;vector<pair<int,int>>two;if(!n0){for(size_t a=0;a<C.size();a++)if(B.enough({&t,&C[a]},1,1))one.push_back(a);for(size_t a=0;a<C.size();a++)for(size_t b=a+1;b<C.size();b++)if(B.enough({&t,&C[a],&C[b]},1,1))two.push_back({a,b});}fprintf(fo,"R %d %d |",i,n0?0:one.size()?1:two.size()?2:3);for(int a:one)fprintf(fo," %d",a);fprintf(fo," |");for(auto&q:two)fprintf(fo," %d,%d",q.first,q.second);fprintf(fo,"\n");fflush(fo);}fclose(fo);return 0;}
  // power: accepted pairs of planted answers (z = (x*m1+y*m2+x*y) mod md of companions a, b) tested on my own lists, short and long pieces in one pool, further pieces of 3 to 12 items
  if(m=="power"){auto co=readLines(v[4]);vector<Prog>C;for(auto&s:co)C.push_back(pprog(s));int NL=atoi(v[5]);mt19937_64 R(99);auto rl=[&](int n){vector<int>w(n);int k=R()%6,a=IT[R()%K],b=IT[R()%K];if(k==0)for(int&z:w)z=IT[R()%K];else if(k==1){int q=1+R()%6;for(int i=0;i<n;i++)w[i]=i<q?IT[R()%K]:w[i-q];}else if(k==2){int c=R()%(n+1);for(int i=0;i<n;i++)w[i]=i<c?a:b;}else if(k==3){int c=1+R()%9;for(int&z:w)z=(int)(R()%10)<c?a:b;}else if(k==4){for(int&z:w)z=IT[R()%K];sort(w.begin(),w.begin()+R()%(n+1));}else{for(int&z:w)z=(R()%8)?a:IT[R()%K];}return w;};
    vector<vector<int>>B;Lists T(5);for(long i=T.st[3];i<T.st[6];i++){vector<int>d;for(long j=i;j>0;j=T.par[j])d.push_back(T.sym[j]);reverse(d.begin(),d.end());B.push_back(d);}for(int i=0;i<NL;i++){auto w=rl(6+R()%40);B.push_back(w);auto q=w;int j=R()%(q.size()-1);swap(q[j],q[j+1]);B.push_back(q);q=w;shuffle(q.begin(),q.end(),R);B.push_back(q);}
    vector<vector<int>>E;for(int n:{3,3,3,4,4,5,6,8,10,12})E.push_back(rl(n));int nb=B.size(),ne=2*E.size();auto val=[&](const Prog&p,const vector<int>&w){St y{p.a0,p.h0};for(int x:w)go(p,y,x);return y.a.none?(long)-(1L<<40):(long)y.a.v;};
    vector<vector<int>>all=B;for(auto&e:E){for(auto&w:B){auto q=w;q.insert(q.end(),e.begin(),e.end());all.push_back(q);}for(auto&w:B){auto q=e;q.insert(q.end(),w.begin(),w.end());all.push_back(q);}}
    vector<vector<int>>cv(C.size()),raw(C.size());for(size_t a=0;a<C.size();a++){map<long,int>mm;for(auto&w:all){long x=val(C[a],w);raw[a].push_back(x==-(1L<<40)?-9:(int)x);cv[a].push_back(mm.emplace(x,(int)mm.size()).first->second);}}
    ifstream in(v[3]);string l;int spec[5]={-1};long tot=0,bad=0;int na=0;while(getline(in,l)){if(l[0]=='P'){sscanf(l.c_str(),"P %d %d %d %d %d",spec,spec+1,spec+2,spec+3,spec+4);continue;}if(spec[0]<0)continue;string pr=l.substr(l.rfind('|')+1);vector<int>z(all.size());for(size_t i=0;i<all.size();i++){long x=raw[spec[0]][i],y=raw[spec[1]][i],q=(x*spec[2]+y*spec[3]+x*y)%spec[4];z[i]=q<0?q+spec[4]:q;}istringstream s(pr);string t;int n=0,b=0;while(s>>t){int a1,b1;sscanf(t.c_str(),"%d,%d",&a1,&b1);n++;unordered_map<long,int>g;bool ok=true;long coll=0;for(int u=0;u<nb&&ok;u++){long k=(long)z[u]*4000000000000L+(long)cv[a1][u]*2000000L+cv[b1][u];int w=g.emplace(k,u).first->second;if(w==u)continue;coll++;for(int e=1;e<=ne;e++){size_t i=(size_t)e*nb+u,j=(size_t)e*nb+w;if(z[i]!=z[j]||cv[a1][i]!=cv[a1][j]||cv[b1][i]!=cv[b1][j]){ok=false;break;}}}b+=!ok;}printf("answer %d: accepted pairs %d, refuted by my lists %d\n",na++,n,b);tot+=n;bad+=b;spec[0]=-1;}
    printf("%s: planted answers %d, accepted pairs %ld, refuted %ld (pieces %d, further pieces %d)\n",f.c_str(),na,tot,bad,nb,ne);return 0;}
  return 1;}
