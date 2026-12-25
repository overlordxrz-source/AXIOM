// RECOUNT for PAIRS1.  Second program, written by the third checker before anybody has seen a label of the wide family.  Words, trees, parser and lists come from results/PAIRS1_check2_prog/rec.cpp (second checker);
// the rule for companions, the search, the own long lists and the lock are new and follow the TEXT, not pairs.cpp.  Build: c++ -O3 -march=native -std=c++17 -o /private/tmp/recount/recount recount.cpp
//  recount loops FAMILY GENFILE OUT       own listing of the loops, compared with the Q lines of GENFILE.  No labels
//  recount comp  FAMILY GENFILE           own companions and groups by the text, compared with the G lines of GENFILE.  No labels
//  recount given FAMILY GENFILE LISTS ANSWERS OUT   brute force for ready-made answers (hand-made or planted, no loops)
//  recount label FAMILY GENFILE LISTS PART PARTS OUT   labels.  Writes OUT.same.txt (the first program's long lists), OUT.pooled.txt (these AND own long lists), OUT.struck.txt (what only the own lists refute, with a witness)
//  LISTS: the long pieces, further pieces and growth lists of the first program (lists_dev.txt, lists_wide.txt; made by lists_dump.py)
#include <algorithm>
#include <cassert>
#include <chrono>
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
#include <unistd.h>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std; typedef __int128 I; typedef unsigned long long u64;
static const char*LOCK="/Users/overlord/Projects/AXIOM/results/PAIRS1/REGISTERED.txt"; static const u64 OWNSEED=9172635411ull;
struct V{bool none;I v;}; static const V NONE{true,0};
struct LT{bool operator()(const V&a,const V&b)const{return a.none!=b.none?a.none:(!a.none&&a.v<b.v);}};
static bool same(const V&a,const V&b){return a.none==b.none&&(a.none||a.v==b.v);}
enum Op{oAdd,oMax,oMin,oEls,oMul,oEq}; static const char*OPN[]={"add","max","min","els","mul","eq"};
static inline V word(Op o,const V&a,const V&b){
  if(o==oEq)return {false,(I)(same(a,b)?1:0)};
  if(o==oAdd||o==oMul){if(a.none||b.none)return NONE;return {false,o==oAdd?a.v+b.v:a.v*b.v};}
  if(a.none)return b; if(b.none)return a;
  if(o==oEls)return a; if(o==oMax)return a.v<b.v?b:a; return b.v<a.v?b:a;}
// trees: 0..5 are the leaves v x 0 1 none h, the others lie in a pool
struct Node{int op,l,r;}; static vector<Node>pool(6);
static V eval(int t,const V*L){if(t<6)return L[t];const Node&n=pool[t];V a=n.l<6?L[n.l]:eval(n.l,L),b=n.r<6?L[n.r]:eval(n.r,L);return word((Op)n.op,a,b);}
static bool hasH(int t){return t<6?t==5:hasH(pool[t].l)||hasH(pool[t].r);}
static string txt(int t,char me='v'){static const char*N[]={"v","x","0","1","none","h"};if(t==0)return string(1,me);if(t<6)return N[t];return string(OPN[pool[t].op])+"("+txt(pool[t].l,me)+","+txt(pool[t].r,me)+")";}
static int mk(int op,int l,int r){pool.push_back({op,l,r});return pool.size()-1;}
static vector<int> trees(const vector<int>&leaves,const vector<int>&ops,int most){vector<int>all=leaves,t1;for(int a:leaves)for(int b:leaves)for(int o:ops)if(most>0)t1.push_back(mk(o,a,b));all.insert(all.end(),t1.begin(),t1.end());if(most>1){for(int o:ops)for(int a:t1)for(int b:leaves){all.push_back(mk(o,a,b));all.push_back(mk(o,b,a));}}return all;}
struct Prog{int h;V h0;int a;V a0;}; // h<0: no helper.  The answer reads the helper as it was BEFORE this item
static string stx(const V&a){return a.none?"none":a.v==0?"0":"1";}
static string ptx(const Prog&p){string s;if(p.h>=0)s="h="+stx(p.h0)+"; h<-"+txt(p.h,'h')+" | ";return s+"v="+stx(p.a0)+"; v<-"+txt(p.a);}
struct St{V a,h;}; static vector<int>IT; static int K;
static const I HUGEV=(I)1<<60; // a helper such as h<-h+h passes every bound on 256 items; it is held at 2^60 (sign kept): far above 10^12, not reached within the 45 items of a long list, and h*h still fits, so that nothing wraps round
static inline V hold(V a){if(!a.none){if(a.v>HUGEV)a.v=HUGEV;if(a.v<-HUGEV)a.v=-HUGEV;}return a;}
static inline void go(const Prog&p,St&s,int x){V X{false,(I)x};V L[6]={s.a,X,{false,0},{false,1},NONE,s.h};if(p.h>=0){V M[6]={s.h,X,{false,0},{false,1},NONE,NONE};s.h=hold(eval(p.h,M));}s.a=eval(p.a,L);}
static int parse(const string&s,size_t&i){size_t j=i;while(j<s.size()&&isalnum(s[j]))j++;string w=s.substr(i,j-i);i=j;if(i<s.size()&&s[i]=='('){i++;int a=parse(s,i);assert(s[i]==',');i++;int b=parse(s,i);assert(s[i]==')');i++;for(int o=0;o<6;o++)if(w==OPN[o])return mk(o,a,b);abort();}
  if(w=="v")return 0;if(w=="x")return 1;if(w=="0")return 2;if(w=="1")return 3;if(w=="none")return 4;if(w=="h")return 5;fprintf(stderr,"word %s\n",w.c_str());abort();}
static V pst(const string&s){return s=="none"?NONE:V{false,(I)atoi(s.c_str())};}
static Prog pprog(const string&s){Prog p{-1,NONE,0,NONE};string b=s;size_t q=s.find(" | ");if(q!=string::npos){string a=s.substr(0,q);b=s.substr(q+3);size_t z=a.find("; h<-");p.h0=pst(a.substr(2,z-2));string e=a.substr(z+5);for(char&c:e)if(c=='h')c='v';size_t i=0;p.h=parse(e,i);}size_t z=b.find("; v<-");p.a0=pst(b.substr(2,z-2));size_t i=0;string e=b.substr(z+5);p.a=parse(e,i);assert(ptx(p)==s);return p;}
// lists of 0..D items, shorter first, first item most significant
struct Lists{int D;vector<long>st;vector<int>par,sym,len;Lists(int d):D(d){st={0};long q=1;for(int i=0;i<=d+1;i++){st.push_back(st.back()+q);q*=K;}long S=st[D+1];par.assign(S,-1);sym.assign(S,0);len.assign(S,0);for(int l=1;l<=D;l++)for(long i=st[l];i<st[l+1];i++){long r=i-st[l];par[i]=st[l-1]+r/K;sym[i]=IT[r%K];len[i]=l;}}
  vector<int> items(long i)const{vector<int>w;for(;i>0;i=par[i])w.push_back(sym[i]);reverse(w.begin(),w.end());return w;}};
struct FP{u64 a,b;bool operator==(const FP&o)const{return a==o.a&&b==o.b;}}; struct FPh{size_t operator()(const FP&f)const{return f.a^(f.b*0x9E3779B97F4A7C15ull);}};
static FP fp(const vector<int>&r){u64 a=0x243F6A8885A308D3ull,b=0x13198A2E03707344ull;for(int x:r){a=(a^(u64)(x+1))*0xFF51AFD7ED558CCDull;a^=a>>32;b=(b+(u64)(x+7))*0xC4CEB9FE1A85EC53ull;b^=b>>29;}return {a,b};}
static bool bigv(const V&v,I c){return !v.none&&(v.v>c||v.v<-c);}
struct Fam{vector<int>items,ops;int G,base;};
static Fam fam(const string&n){if(n=="dev")return {{0,1},{oAdd,oMul,oMax,oEq},8,8};if(n=="wide")return {{-1,0,1,2},{oAdd,oMax,oMin,oEls,oMul,oEq},6,5};fprintf(stderr,"unknown family\n");exit(2);}
struct Namer{unordered_map<u64,int>m;bool sawNone=false;int nn=0,k=0;int of(const V&v){if(v.none){if(!sawNone){sawNone=true;nn=k++;}return nn;}assert(!bigv(v,(I)1<<62));auto r=m.emplace((u64)(long long)v.v,k);if(r.second)k++;return r.first->second;}};
static vector<int> names(const vector<V>&b,long from,long to){Namer n;vector<int>r;r.reserve(to-from);for(long i=from;i<to;i++)r.push_back(n.of(b[i]));return r;}
// values on all lists; false as soon as one passes cap
static bool table(const Prog&p,const Lists&T,vector<V>&r,I cap){long S=T.st[T.D+1];static vector<St>s;s.resize(S);r.resize(S);s[0]={p.a0,p.h0};r[0]=p.a0;for(long i=1;i<S;i++){s[i]=s[T.par[i]];go(p,s[i],T.sym[i]);r[i]=s[i].a;if(bigv(r[i],cap))return false;}return true;}
struct Gen{string head,tried;vector<string>q,g;vector<int>mark,grp,grp90,flat;};
static Gen readGen(const char*f){Gen G;ifstream in(f);string l;while(getline(in,l)){if(l.rfind("family ",0)==0)G.head=l;else if(l.rfind("loops tried ",0)==0)G.tried=l;else if(l.rfind("Q ",0)==0){int i,m,n;sscanf(l.c_str(),"Q %d %d %n",&i,&m,&n);assert(i==(int)G.q.size());G.q.push_back(l.substr(n));G.mark.push_back(m);}else if(l.rfind("G ",0)==0){int i,a,b,c,n;sscanf(l.c_str(),"G %d %d %d %d %n",&i,&a,&b,&c,&n);assert(i==(int)G.g.size());G.g.push_back(l.substr(n));G.grp.push_back(a);G.grp90.push_back(b);G.flat.push_back(c);}}assert(G.q.size()&&G.g.size()&&G.head.size()&&G.tried.size());return G;}
// ---------- the loops, without labels.  Nothing here runs a loop on more than G items
static int doLoops(const string&fn,const char*gen,const char*out){Fam F=fam(fn);IT=F.items;K=IT.size();Lists T(F.G);const long S=T.st[F.G+1],U0=T.st[3];Gen G=readGen(gen);vector<int>l5={0,1,2,3,4},l6={0,1,2,3,4,5};auto hf=trees(l5,F.ops,2),h1=trees(l5,F.ops,1),at=trees(l6,F.ops,2);V st[3]={{false,0},{false,1},NONE};const I LIM=1000000;
  auto bytes=[](const vector<int>&q){return string((const char*)q.data(),q.size()*4);};auto raw=[&](const vector<V>&b){vector<int>q(b.size());for(size_t i=0;i<b.size();i++)q[i]=b[i].none?1<<30:(int)b[i].v;return q;};vector<V>b;
  FILE*fe=fopen(out,"w");vector<Prog>H;{Lists T8(8);unordered_set<string>seen;for(int t:h1)for(auto&s:st){Prog p{-1,NONE,t,s};bool ok=table(p,T8,b,LIM);assert(ok);if(seen.insert(bytes(raw(b))).second)H.push_back({t,s,0,s});}}
  unordered_set<string>fAll,fPart;long fbig=0;for(int t:hf)for(auto&s:st){Prog p{-1,NONE,t,s};if(!table(p,T,b,LIM)){fbig++;fprintf(fe,"FREE\t%s\n",ptx(p).c_str());continue;}fAll.insert(bytes(raw(b)));fPart.insert(bytes(names(b,U0,S)));}
  long tried=0,expl=0,free=0,konst=0;unordered_set<string>cls;for(auto&h:H)for(int t:at){if(t<6||!hasH(t))continue;for(auto&s:st){tried++;Prog p{h.h,h.h0,t,s};if(!table(p,T,b,LIM)){expl++;fprintf(fe,"LOOP\t%s\n",ptx(p).c_str());continue;}if(fAll.count(bytes(raw(b)))){free++;continue;}auto r=names(b,U0,S);if(*max_element(r.begin(),r.end())==0){konst++;continue;}cls.insert(bytes(r));}}
  long miss=0,markbad=0,marked=0;unordered_set<string>theirs;for(size_t i=0;i<G.q.size();i++){Prog p=pprog(G.q[i]);bool ok=table(p,T,b,LIM);assert(ok);auto r=names(b,U0,S);string z=bytes(r);if(!cls.count(z)||!theirs.insert(z).second)miss++;bool m=fPart.count(z);marked+=m;markbad+=m!=(bool)G.mark[i];FP f=fp(r);fprintf(fe,"Q\t%016llx%016llx\n",f.a,f.b);}fclose(fe);
  printf("%s: writings tried %ld, exploding %ld, exactly the answers of a helper-free loop %ld, constant %ld, different loops %zu | in the first program's list %zu, not in mine or twice %ld | marked by me %ld, marks that differ %ld | helper-free writings that explode %ld\n",fn.c_str(),tried,expl,free,konst,cls.size(),G.q.size(),miss,marked,markbad,fbig);return 0;}
// ---------- the companions, by the text: (a) never beyond 4 times the largest item, or (b) a plain sum: every step adds something that depends on the item alone, the start value is a number
enum Kind{Bounded,Plain,PlainAfterNone,Other};
static Kind kind(const Prog&p,I&largest){int mx=0;for(int a:IT)mx=max(mx,abs(a));set<V,LT>now={p.a0};I m=0;map<int,set<pair<bool,I>>>adds;bool fromNone=false,backToNone=false;for(int n=1;n<=128;n++){set<V,LT>nx;for(auto&a:now)for(int x:IT){St s{a,NONE};go(p,s,x);if(a.none)fromNone=true;else if(s.a.none)backToNone=true;else adds[x].insert({false,s.a.v-a.v});if(!s.a.none)m=max(m,s.a.v<0?-s.a.v:s.a.v);nx.insert(s.a);}now=nx;
    bool sum=!backToNone;for(auto&z:adds)if(z.second.size()>1)sum=false;if(m>4*mx&&!sum){largest=m;return Other;}} // beyond the bound and already not a plain sum: out, no need to go on
  largest=m;if(m<=4*mx)return Bounded;return fromNone?PlainAfterNone:Plain;}
static int doComp(const string&fn,const char*gen){Fam F=fam(fn);IT=F.items;K=IT.size();Lists T(F.base+3);long S=T.st[T.D+1],U0=T.st[3];int n=S-U0;Gen G=readGen(gen);auto hf=trees({0,1,2,3,4},F.ops,2);V st[3]={{false,0},{false,1},NONE};map<vector<int>,int>ix;vector<vector<int>>C;vector<V>b;long cnt[4]={0,0,0,0},konst=0;I big=0;set<vector<int>>loose,plainC,nl;vector<string>pn;
  for(int t:hf)for(auto&s:st){Prog p{-1,NONE,t,s};I m;Kind k=kind(p,m);cnt[k]++;if(k==Other)continue;bool ok=table(p,T,b,(I)1<<60);assert(ok);auto r=names(b,U0,S);if(*max_element(r.begin(),r.end())==0){konst++;continue;}loose.insert(r);if(k==PlainAfterNone){if(!ix.count(r)&&nl.insert(r).second)printf("only if a start from none were allowed: %s\n",ptx(p).c_str());continue;}big=max(big,m);if(k==Plain&&plainC.insert(r).second)pn.push_back(ptx(p));if(ix.emplace(r,(int)C.size()).second)C.push_back(r);}
  int c=C.size(),bad=0;set<int>seen;vector<vector<int>>th;for(auto&s:G.g){Prog p=pprog(s);I m;Kind k=kind(p,m);table(p,T,b,(I)1<<60);auto r=names(b,U0,S);th.push_back(r);auto it=ix.find(r);if(it==ix.end()||!seen.insert(it->second).second||k>Plain)bad++;}
  printf("%s: writings bounded %ld, plain sums %ld, plain only after starting from none %ld, out %ld; constant %ld | different companions %d (with those that start from none %zu), of them plain sums %zu, largest value within 128 items %lld | in the first program's list %zu, wrong or missing %d\n",fn.c_str(),cnt[0],cnt[1],cnt[2],cnt[3],konst,c,loose.size(),plainC.size(),(long long)big,G.g.size(),bad+(int)(c!=(int)G.g.size()));printf("plain sums:");for(auto&s:pn)printf(" [%s]",s.c_str());puts("");
  // near copies on the first program's writings: hits of the best guess, counted exactly
  int near[2]={0,0};vector<vector<int>>g(2);for(int z=0;z<2;z++){g[z].resize(c);iota(g[z].begin(),g[z].end(),0);}int flat=0,flatbad=0;for(int a=0;a<c;a++){map<int,int>m;for(int x:th[a])m[x]++;int t=0;for(auto&z:m)t=max(t,z.second);bool f=100L*t>=99L*n;flat+=f;flatbad+=f!=(bool)G.flat[a];}
  for(int a=0;a<c;a++)for(int q=a+1;q<c;q++){unordered_map<long,int>m;for(int i=0;i<n;i++)m[(long)th[a][i]<<32|th[q][i]]++;unordered_map<int,int>ma,mb;for(auto&z:m){int&u=ma[(int)(z.first>>32)];u=max(u,z.second);int&w=mb[(int)(z.first&0xffffffff)];w=max(w,z.second);}long sa=0,sb=0;for(auto&z:ma)sa+=z.second;for(auto&z:mb)sb+=z.second;for(int z=0;z<2;z++){long lim=z?90:99;if(100*sa>=lim*n&&100*sb>=lim*n){near[z]++;int x=g[z][a],y=g[z][q];for(int&w:g[z])if(w==max(x,y))w=min(x,y);}}}
  int gd=0;for(int a=0;a<c;a++)gd+=(g[0][a]!=G.grp[a])+(g[1][a]!=G.grp90[a]);map<int,int>sz;for(int a=0;a<c;a++)if(G.flat[a])sz[g[0][a]]++;printf("near copies at 99%%: %d, groups %zu | at 90%%: groups %zu | group numbers that differ from the first program %d | nearly constant %d, marks that differ %d, they lie in %zu group(s)\n",near[0],set<int>(g[0].begin(),g[0].end()).size(),set<int>(g[1].begin(),g[1].end()).size(),gd,flat,flatbad,sz.size());return 0;}
// ---------- labels.  A thing (answer or companion) in one pool of pieces: name of its value on every piece, and name of the whole row of its values after every further piece.  Both names are exact.
// "Enough" for a set Z: pieces with equal values of all of Z have equal rows of every member of Z
struct Pool{vector<vector<int>>p,back,front;}; struct Thing{vector<int>val[3],row[3];};
static vector<int> rowNames(const vector<int>&m,size_t n,size_t w){unordered_map<string,int>d;vector<int>r(n);for(size_t i=0;i<n;i++)r[i]=d.emplace(string((const char*)&m[i*w],w*4),(int)d.size()).first->second;return r;}
struct Judge{Fam F;Lists T;long U0,U;vector<vector<int>>ext;vector<Pool>L;vector<vector<int>>grow[2];vector<uint32_t>gen;vector<u64>key;vector<int>rep;uint32_t t=0;vector<int>gw;int distinct=0,w1=0,w2=0,wz=0;
  Judge(const Fam&f):F(f),T(f.base+3),gen(1<<15,0),key(1<<15),rep(1<<15){U0=T.st[3];U=T.st[F.base+1];map<vector<int>,int>num;for(long i=0;i<T.st[T.D+1];i++)num[T.items(i)]=i;for(long u=U0;u<U;u++){vector<int>e;for(long q=T.st[3];q<T.st[4];q++){auto a=T.items(u),x=T.items(q),c=x;a.insert(a.end(),x.begin(),x.end());auto d=T.items(u);c.insert(c.end(),d.begin(),d.end());e.push_back(num.at(a));e.push_back(num.at(c));}ext.push_back(e);}}
  bool grows(const Prog&p,int which){for(auto&w:grow[which]){St y{p.a0,p.h0};for(int x:w){go(p,y,x);if(bigv(y.a,(I)1000000000000ll)){gw=w;return true;}}}return false;}
  bool shortThing(const Prog&p,Thing&t,I cap){static vector<V>b;if(!table(p,T,b,cap))return false;fromShort(names(b,0,b.size()),t);return true;}
  void fromShort(const vector<int>&nm,Thing&t){size_t w=ext[0].size();vector<int>m;m.reserve((U-U0)*w);t.val[0].assign(nm.begin()+U0,nm.begin()+U);for(auto&e:ext)for(int i:e)m.push_back(nm[i]);t.row[0]=rowNames(m,U-U0,w);}
  bool longThing(const Prog&p,Thing&t,int k,I cap){Pool&P=L[k-1];size_t N=P.p.size(),nb=P.back.size(),nf=P.front.size(),w=nb+nf;Namer a;vector<int>v(N),m(N*w);Namer v0;auto run=[&](St&y,const vector<int>&l){for(int x:l){go(p,y,x);if(bigv(y.a,cap))return false;}return true;};vector<St>pre;for(auto&q:P.front){St y{p.a0,p.h0};if(!run(y,q))return false;pre.push_back(y);}
    for(size_t i=0;i<N;i++){St y{p.a0,p.h0};if(!run(y,P.p[i]))return false;v[i]=v0.of(y.a);for(size_t e=0;e<nb;e++){St z=y;if(!run(z,P.back[e]))return false;m[i*w+e]=a.of(z.a);}for(size_t e=0;e<nf;e++){St z=pre[e];if(!run(z,P.p[i]))return false;m[i*w+nb+e]=a.of(z.a);}}t.val[k]=v;t.row[k]=rowNames(m,N,w);return true;}
  bool ok(const Thing*const*Z,int m,int k){t++;distinct=0;int n=Z[0]->val[k].size();const int*v[3],*r[3];for(int z=0;z<m;z++){v[z]=Z[z]->val[k].data();r[z]=Z[z]->row[k].data();}for(int u=0;u<n;u++){u64 q=0;for(int z=0;z<m;z++)q=q<<21|(u64)v[z][u];uint32_t s=(uint32_t)((q*0xD6E8FEB86659FD93ull)>>49);while(gen[s]==t&&key[s]!=q)s=(s+1)&32767;if(gen[s]!=t){gen[s]=t;key[s]=q;rep[s]=u;distinct++;continue;}int w=rep[s];for(int z=0;z<m;z++)if(r[z][u]!=r[z][w]){w1=w;w2=u;wz=z;return false;}}return true;}
  bool okTheirs(const Thing*const*Z,int m){return ok(Z,m,0)&&ok(Z,m,1);}
};
static void readLists(const char*f,Judge&J){Pool P;ifstream in(f);string l;while(getline(in,l)){istringstream s(l);string k;s>>k;vector<int>w;int x;while(s>>x)w.push_back(x);if(k=="P")P.p.push_back(w);else if(k=="B")P.back.push_back(w);else if(k=="F")P.front.push_back(w);else if(k=="G")J.grow[0].push_back(w);}assert(P.p.size()==7500&&P.back.size()==4&&P.front.size()==4&&J.grow[0].size()>=200);J.L.push_back(P);}
// own long lists: same numbers as in the text (7,500 pieces of 8 to 40 items, 8 further pieces of 3 to 5 items), other kinds of lists, another seed; own growth lists of 256 items
static void ownLists(Judge&J){mt19937_64 R(OWNSEED);auto rnd=[&](int n){return (int)(R()%(u64)n);};auto any=[&]{return IT[rnd(K)];};auto make=[&](int n){vector<int>w(n);int k=rnd(6),a=any(),b=any();if(k==0)for(int&z:w)z=any();else if(k==1){int q=1+rnd(6);for(int i=0;i<n;i++)w[i]=i<q?any():w[i-q];}else if(k==2){int c=rnd(n+1);for(int i=0;i<n;i++)w[i]=i<c?a:b;}else if(k==3){int c=1+rnd(9);for(int&z:w)z=rnd(10)<c?a:b;}else if(k==4){for(int&z:w)z=any();sort(w.begin(),w.begin()+rnd(n+1));}else for(int&z:w)z=rnd(8)?a:any();return w;};
  Pool P;for(int i=0;i<2500;i++){auto w=make(8+rnd(33));P.p.push_back(w);auto q=w;int j=rnd(q.size()-1);swap(q[j],q[j+1]);P.p.push_back(q);q=w;for(int z=q.size()-1;z>0;z--)swap(q[z],q[rnd(z+1)]);P.p.push_back(q);}for(int i=0;i<8;i++){vector<int>w(3+(i%4)%3);for(int&z:w)z=any();(i<4?P.back:P.front).push_back(w);}J.L.push_back(P);
  for(int i=0;i<200;i++){vector<int>w(256);if(i%2){int q=5+rnd(8);for(int z=0;z<256;z++)w[z]=z<q?any():w[z-q];}else for(int&z:w)z=any();J.grow[1].push_back(w);}}
static string lt(const vector<int>&w){string s;for(int x:w)s+=(s.size()?" ":"")+to_string(x);return s;}
int main(int c,char**v){if(c<4){fprintf(stderr,"see the first lines of recount.cpp\n");return 2;}string m=v[1],f=v[2];
  if(m=="label"&&f!="dev"&&access(LOCK,F_OK)!=0){fprintf(stderr,"refused: no labels outside the development family before %s exists\n",LOCK);return 9;}
  {Prog d=pprog("h=1; h<-add(h,h) | v=0; v<-min(h,x)");IT={0,1};St s{d.a0,d.h0};for(int i=0;i<256;i++){go(d,s,1);assert(!s.h.none&&s.h.v>0&&s.a.v==1);}} // the doubling helper must not wrap round
  if(m=="loops"&&c==5)return doLoops(f,v[3],v[4]);if(m=="comp"&&c==4)return doComp(f,v[3]);if(!((m=="label"&&c==8)||(m=="given"&&c==7))){fprintf(stderr,"wrong call\n");return 2;}
  Fam F=fam(f);IT=F.items;K=IT.size();Judge J(F);Gen G=readGen(v[3]);readLists(v[4],J);ownLists(J);const int C=G.g.size();const I CAP=1000000000000ll;vector<Thing>co(C);vector<Prog>cp(C);for(int a=0;a<C;a++){Prog p=cp[a]=pprog(G.g[a]);bool g=J.shortThing(p,co[a],CAP)&&J.longThing(p,co[a],1,CAP)&&J.longThing(p,co[a],2,CAP);assert(g);}
  if(m=="given"){FILE*fi=fopen(v[5],"rb"),*fo=fopen(v[6],"w");assert(fi&&fo);long S=J.T.st[J.T.D+1];const size_t N=7500;int hd,n=0;double ms=0;while(fread(&hd,4,1,fi)==1){vector<int>s(S),l(9*N);size_t g1=fread(s.data(),4,S,fi),g2=fread(l.data(),4,9*N,fi);assert(g1==(size_t)S&&g2==9*N);auto t0=chrono::steady_clock::now();Thing t;J.fromShort(s,t);t.val[1].assign(l.begin(),l.begin()+N);vector<int>r(8*N);for(size_t i=0;i<N;i++)for(int e=0;e<8;e++)r[i*8+e]=l[(e+1)*N+i];t.row[1]=rowNames(r,N,8);const Thing*Z[3]={&t,0,0};bool n0=J.okTheirs(Z,1);vector<int>one;vector<pair<int,int>>two;if(!n0){for(int a=0;a<C;a++){Z[1]=&co[a];if(J.okTheirs(Z,2))one.push_back(a);}for(int a=0;a<C;a++)for(int b=a+1;b<C;b++){Z[1]=&co[a];Z[2]=&co[b];if(J.okTheirs(Z,3))two.push_back({a,b});}}ms+=chrono::duration<double,milli>(chrono::steady_clock::now()-t0).count();fprintf(fo,"R %d %d |",n++,n0?0:one.size()?1:two.size()?2:3);for(int a:one)fprintf(fo," %d",a);fprintf(fo," |");for(auto&q:two)fprintf(fo," %d,%d",q.first,q.second);fprintf(fo,"\n");}fclose(fo);printf("%d answers, %.1f ms each for every companion and every pair\n",n,ms/n);return 0;}
  int part=atoi(v[5]),parts=atoi(v[6]);assert(parts>0&&part>=0&&part<parts);string o=v[7];FILE*fo[2]={fopen((o+".same.txt").c_str(),"w"),fopen((o+".pooled.txt").c_str(),"w")},*fs=fopen((o+".struck.txt").c_str(),"w");assert(fo[0]&&fo[1]&&fs);for(int z=0;z<2;z++){fprintf(fo[z],"%s\nRECOUNT by recount.cpp, part %d of %d; the lines above and below are taken over from the listing; long lists: %s\n%s\n",G.head.c_str(),part,parts,z?"the first program's and own ones, seed 9172635411":"the first program's",G.tried.c_str());for(int a=0;a<C;a++)fprintf(fo[z],"C %d %s\n",a,G.g[a].c_str());}
  struct Out{int lab=3;vector<int>one;vector<pair<int,int>>two;int maxd=0,struck=0,coll=1<<30;};
  for(size_t i=part;i<G.q.size();i+=parts){Prog p=pprog(G.q[i]);Out O[2];Thing t;bool g0=J.grows(p,0)||!J.shortThing(p,t,CAP)||!J.longThing(p,t,1,CAP);J.gw.clear();bool g1=g0||J.grows(p,1)||!J.longThing(p,t,2,CAP);if(g0)O[0].lab=4;if(g1)O[1].lab=4;if(g1&&!g0)fprintf(fs,"S %zu grows on an own list [%s] | %s\n",i,lt(J.gw).c_str(),G.q[i].c_str());
    // a set of values: 0 refuted on short lists or on the first program's long lists, 1 refuted by the own lists only, 2 no contradiction
    auto test=[&](const Thing*const*Z,int k,int&d0,int&d1){if(!J.ok(Z,k,0))return (int)(k>1);d0=J.distinct;if(!J.ok(Z,k,1))return (int)(k>1);d1=J.distinct;if(g1)return 2;if(J.ok(Z,k,2))return 2;return 1;};
    auto wit=[&](const char*what,int a,int b){const Pool&P=J.L[1];const Prog&z=J.wz==0?p:cp[J.wz==1?a:b];string e="?";auto val=[&](const vector<int>&x,const vector<int>&y){St s{z.a0,z.h0};for(int q:x)go(z,s,q);for(int q:y)go(z,s,q);return s.a;};for(int k=0;k<8;k++){const auto&f=k<4?P.back[k]:P.front[k-4];if(!same(k<4?val(P.p[J.w1],f):val(f,P.p[J.w1]),k<4?val(P.p[J.w2],f):val(f,P.p[J.w2]))){e=(k<4?"behind [":"front [")+lt(f)+"]";break;}}fprintf(fs,"S %zu %s %d %d value %d pieces [%s] [%s] %s | %s\n",i,what,a,b,J.wz,lt(P.p[J.w1]).c_str(),lt(P.p[J.w2]).c_str(),e.c_str(),G.q[i].c_str());};
    int d0=0,d1=0;if(!g0){const Thing*Z[3]={&t,0,0};int q=test(Z,1,d0,d1);if(q==1)wit("nothing",-1,-1);bool open[2]={q==0,!g1&&q!=2};if(q)O[0].lab=0;if(!g1&&q==2)O[1].lab=0;
      if(open[0]||open[1]){for(int a=0;a<C;a++){Z[1]=&co[a];int r=test(Z,2,d0,d1);if(r&&open[0])O[0].one.push_back(a);if(r==2&&open[1])O[1].one.push_back(a);if(r==1&&open[1]){O[1].struck++;wit("one",a,-1);}}for(int z=0;z<2;z++)if(open[z]&&O[z].one.size()){O[z].lab=1;open[z]=false;}}
      if(open[0]||open[1]){for(int a=0;a<C;a++)for(int b=a+1;b<C;b++){Z[1]=&co[a];Z[2]=&co[b];int r=test(Z,3,d0,d1);if(!r)continue;for(int z=0;z<2;z++)if(open[z]&&(z==0||r==2)){O[z].two.push_back({a,b});O[z].maxd=max(O[z].maxd,d0);O[z].coll=min(O[z].coll,7500-d1);}if(r==1&&open[1]){O[1].struck++;wit("pair",a,b);}}for(int z=0;z<2;z++)if(open[z])O[z].lab=O[z].two.size()?2:3;}}
    for(int z=0;z<2;z++){Out&q=O[z];fprintf(fo[z],"L %zu %d %zu %zu %d %d %d %s |",i,q.lab,q.lab==1?q.one.size():0,q.lab==2?q.two.size():0,q.maxd,q.struck,q.lab==2?q.coll:-1,G.q[i].c_str());if(q.lab==1)for(int a:q.one)fprintf(fo[z]," %d",a);if(q.lab==2)for(auto&x:q.two)fprintf(fo[z]," %d,%d",x.first,x.second);fprintf(fo[z],"\n");if(i%200==(size_t)part)fflush(fo[z]);}fflush(fs);}
  for(int z=0;z<2;z++){fprintf(fo[z],"finished\n");fclose(fo[z]);}fprintf(fs,"finished\n");fclose(fs);return 0;}
