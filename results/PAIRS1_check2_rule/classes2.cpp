// Own listing of the loops of a family, NO LABELS, NO COMPANIONS TESTED.  How many classes stay in that are only a helper-free loop (as answers on lists of 3 to 6(8) items, or up to renaming)?
// Do members of one class part on longer lists?   ./classes wide|dev
#include <cstdio>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <random>
#include <unordered_map>
#include <unordered_set>
using namespace std; typedef __int128 I; typedef uint64_t u64;
const I NO=-((I)1<<100)+12345;
static I w(char o,I a,I b){bool na=a==NO,nb=b==NO;switch(o){case '+':return na||nb?NO:a+b;case '*':return na||nb?NO:a*b;case 'M':return na?b:nb?a:(a>b?a:b);case 'm':return na?b:nb?a:(a<b?a:b);case 'e':return na?b:a;default:return a==b?1:0;}}
struct X{int n;char o,p;int a,b,c,s;};   // n=0 leaf a; n=1 o(a,b); n=2 inner p(a,b), outer o(inner,c) or o(c,inner)
static I ev(const X&e,const I*L){if(!e.n)return L[e.a];if(e.n==1)return w(e.o,L[e.a],L[e.b]);I z=w(e.p,L[e.a],L[e.b]);return e.s?w(e.o,L[e.c],z):w(e.o,z,L[e.c]);}
static vector<X> all(int k,const string&ops){vector<X>v;for(int i=0;i<k;i++)v.push_back({0,0,0,i,0,0,0});for(char o:ops)for(int a=0;a<k;a++)for(int b=0;b<k;b++)v.push_back({1,o,0,a,b,0,0});for(char o:ops)for(char p:ops)for(int a=0;a<k;a++)for(int b=0;b<k;b++)for(int c=0;c<k;c++)for(int s=0;s<2;s++)v.push_back({2,o,p,a,b,c,s});return v;}
static u64 mix(u64 h,u64 z){h^=z+0x9e3779b97f4a7c15ull+(h<<6)+(h>>2);h*=0xff51afd7ed558ccdull;return h^(h>>32);}
int main(int c,char**v){bool wide=!strcmp(v[1],"wide");string ops=wide?"+Mme*=":"+*M=";vector<int>A=wide?vector<int>{-1,0,1,2}:vector<int>{0,1};int G=wide?6:8,K=A.size();
 vector<int>par={-1},sy={0},st={0,1};for(int d=1;d<=G;d++){int a=st[d-1],b=st[d];for(int i=a;i<b;i++)for(int s=0;s<K;s++){par.push_back(i);sy.push_back(s);}st.push_back(par.size());}int S=par.size(),U=st[3];
 mt19937 r(777);vector<vector<int>>lg;for(int i=0;i<300;i++){int n=i<150?G+1+r()%2:8+r()%33,k=r()%3,m=r()%K,q=r()%K;vector<int>x(n);for(auto&z:x)z=k==0?r()%K:k==1?(r()%6?m:r()%K):(r()%2?m:q);lg.push_back(x);}
 I I0[3]={0,1,NO};vector<I>a(S),h(S);
 auto run=[&](const X&e,I i,const X*he,I hi,bool cap){a[0]=i;h[0]=hi;for(int t=1;t<S;t++){I L[6]={a[par[t]],A[sy[t]],0,1,NO,h[par[t]]},M[5]={h[par[t]],A[sy[t]],0,1,NO};a[t]=ev(e,L);if(he)h[t]=ev(*he,M);if(cap&&a[t]!=NO&&(a[t]>1000000||a[t]<-1000000))return false;}return true;};
 auto raw=[&](int f){u64 q=1;for(int t=f;t<S;t++)q=mix(q,(u64)a[t]);return q;};
 auto part=[&](int f,int&cl){unordered_map<u64,int>m;u64 q=1;for(int t=f;t<S;t++)q=mix(q,m.emplace((u64)a[t],(int)m.size()).first->second);cl=m.size();return q;};
 auto longs=[&](const X&e,I i,const X*he,I hi){vector<u64>o;for(auto&x:lg){I p=i,g=hi;bool big=false;for(int s:x){I L[6]={p,A[s],0,1,NO,g},M[5]={g,A[s],0,1,NO};p=ev(e,L);if(he)g=ev(*he,M);if(p!=NO&&(p>(I)1000000000000LL||p<-(I)1000000000000LL)){big=true;break;}if(g!=NO&&(g>(I)1e18||g<-(I)1e18))g=(I)1e18;}o.push_back(big?0xdeadull:(u64)p);}return o;};
 unordered_set<u64>freeAll,free3,freeP;vector<pair<X,I>>help;int cl;auto E5=all(5,ops),E6=all(6,ops);
 for(auto&e:E5)for(I i:I0)if(run(e,i,0,0,true)){bool nw=freeAll.insert(raw(0)).second;free3.insert(raw(U));freeP.insert(part(U,cl));if(nw&&e.n<2)help.push_back({e,i});}
 long tried=0,big=0;unordered_map<u64,u64>rawLong;unordered_set<u64>seenRaw;struct C{int raw3=0,ren=0;bool has=false;vector<long long>tok;int split=0;};unordered_map<u64,C>cls;unordered_map<u64,u64>r2c;
 for(auto&he:help)for(auto&e:E6){bool has=e.n==0?false:(e.a==5||e.b==5||(e.n==2&&e.c==5));if(!has)continue;for(I i:I0){tried++;if(!run(e,i,&he.first,he.second,true)){big++;continue;}u64 q=raw(0);if(freeAll.count(q))continue;
  u64 p;if(seenRaw.insert(q).second){p=part(U,cl);r2c[q]=cl<2?0:p;if(cl<2)continue;auto&k=cls[p];if(free3.count(raw(U)))k.raw3=1;if(freeP.count(p))k.ren=1;}else p=r2c[q];if(!p)continue;
  // token of a long list: name of its value on the short lists (>=0), or -2-value code for a new value, or big
  auto o=longs(e,i,&he.first,he.second);unordered_map<u64,long long>m;for(int t=U;t<S;t++)m.emplace((u64)a[t],(long long)m.size());vector<long long>tk;long long nw=1000000000LL;for(u64 x:o)tk.push_back(x==0xdeadull?-1:m.emplace(x,nw+(long long)m.size()).first->second);
  auto&k=cls[p];if(!k.has){k.has=true;k.tok=tk;}else if(!k.split){unordered_map<long long,long long>f,g;for(size_t t=0;t<tk.size();t++){long long x=k.tok[t],y=tk[t];if(x<0||y<0)continue;bool sx=x<1000000000LL,sy=y<1000000000LL;if(sx!=sy||(sx&&x!=y)||f.emplace(x,y).first->second!=y||g.emplace(y,x).first->second!=x){k.split=1;break;}}}}}
 int n=0,r3=0,rn=0,sp=0;for(auto&k:cls){n++;r3+=k.second.raw3;rn+=k.second.ren;sp+=k.second.split;}
 printf("%s: tried %ld, helpers %zu, over 10^6 %ld, classes on lists of 3 to %d items %d (the program's list) | of them with exactly the answers of a helper-free loop on these lists %d | a helper-free loop up to renaming %d | classes whose members part on 300 longer lists where both stay under 10^12: %d\n",v[1],tried,help.size(),big,G,n,r3,rn,sp);}
