// How many loops of a family have near copies among the other loops (each guesses the other's answer on at least 99% of all lists of 3 to 6 (8) items)?  NO LABELS, no companion is tested.
// ./loopcopies wide|dev SAMPLE      (SAMPLE loops drawn at random, each compared with all classes)
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <random>
#include <algorithm>
#include <unordered_map>
#include <unordered_set>
using namespace std; typedef __int128 I; typedef uint64_t u64; const I NO=-((I)1<<100)+12345;
static I w(char o,I a,I b){bool na=a==NO,nb=b==NO;switch(o){case '+':return na||nb?NO:a+b;case '*':return na||nb?NO:a*b;case 'M':return na?b:nb?a:(a>b?a:b);case 'm':return na?b:nb?a:(a<b?a:b);case 'e':return na?b:a;default:return a==b?1:0;}}
struct X{int n;char o,p;int a,b,c,s;};
static I ev(const X&e,const I*L){if(!e.n)return L[e.a];if(e.n==1)return w(e.o,L[e.a],L[e.b]);I z=w(e.p,L[e.a],L[e.b]);return e.s?w(e.o,L[e.c],z):w(e.o,z,L[e.c]);}
static vector<X> all(int k,const string&ops){vector<X>v;for(int i=0;i<k;i++)v.push_back({0,0,0,i,0,0,0});for(char o:ops)for(int a=0;a<k;a++)for(int b=0;b<k;b++)v.push_back({1,o,0,a,b,0,0});for(char o:ops)for(char p:ops)for(int a=0;a<k;a++)for(int b=0;b<k;b++)for(int c=0;c<k;c++)for(int s=0;s<2;s++)v.push_back({2,o,p,a,b,c,s});return v;}
static u64 mix(u64 h,u64 z){h^=z+0x9e3779b97f4a7c15ull+(h<<6)+(h>>2);h*=0xff51afd7ed558ccdull;return h^(h>>32);}
int main(int c,char**v){bool wide=!strcmp(v[1],"wide");string ops=wide?"+Mme*=":"+*M=";vector<int>A=wide?vector<int>{-1,0,1,2}:vector<int>{0,1};int G=wide?6:8,K=A.size();
 vector<int>par={-1},sy={0},st={0,1};for(int d=1;d<=G;d++){int a=st[d-1],b=st[d];for(int i=a;i<b;i++)for(int s=0;s<K;s++){par.push_back(i);sy.push_back(s);}st.push_back(par.size());}int S=par.size(),U=st[3],n=S-U;
 I I0[3]={0,1,NO};vector<I>a(S),h(S);
 auto run=[&](const X&e,I i,const X*he,I hi){a[0]=i;h[0]=hi;for(int t=1;t<S;t++){I L[6]={a[par[t]],A[sy[t]],0,1,NO,h[par[t]]},M[5]={h[par[t]],A[sy[t]],0,1,NO};a[t]=ev(e,L);if(he)h[t]=ev(*he,M);if(a[t]!=NO&&(a[t]>1000000||a[t]<-1000000))return false;}return true;};
 auto raw=[&](){u64 q=1;for(int t=0;t<S;t++)q=mix(q,(u64)a[t]);return q;};
 unordered_set<u64>fr,seen,cls;vector<pair<X,I>>help;for(auto&e:all(5,ops))for(I i:I0)if(run(e,i,0,0))if(fr.insert(raw()).second&&e.n<2)help.push_back({e,i});
 vector<vector<uint16_t>>N;vector<int>nv;for(auto&he:help)for(auto&e:all(6,ops)){if(!e.n||!(e.a==5||e.b==5||(e.n==2&&e.c==5)))continue;for(I i:I0){if(!run(e,i,&he.first,he.second))continue;u64 q=raw();if(fr.count(q)||!seen.insert(q).second)continue;unordered_map<u64,int>m;vector<uint16_t>x(n);u64 p=1;for(int t=U;t<S;t++){x[t-U]=m.emplace((u64)a[t],(int)m.size()).first->second;p=mix(p,x[t-U]);}if(m.size()<2||!cls.insert(p).second)continue;N.push_back(x);nv.push_back(m.size());}}
 int C=N.size(),smp=min(C,atoi(v[2]));mt19937 r(5);vector<int>o(C);for(int i=0;i<C;i++)o[i]=i;shuffle(o.begin(),o.end(),r);vector<int>num,ma,mb;int with=0;long tot=0;vector<int>cnt;int flat=0;
 for(int k=0;k<smp;k++){int i=o[k],z=0;{vector<int>q(nv[i],0);for(auto y:N[i])q[y]++;if(*max_element(q.begin(),q.end())>=.99*n)flat++;}
  for(int j=0;j<C;j++){if(j==i)continue;if((long)nv[i]*nv[j]>4000000)continue;size_t sz=(size_t)nv[i]*nv[j];if(sz>200000&&(nv[i]>4*nv[j]||nv[j]>4*nv[i]))continue;num.assign(sz,0);ma.assign(nv[i],0);mb.assign(nv[j],0);for(int t=0;t<n;t++){int x=N[i][t],y=N[j][t];int q=++num[(size_t)x*nv[j]+y];if(q>ma[x])ma[x]=q;if(q>mb[y])mb[y]=q;}long sa=0,sb=0;for(int q:ma)sa+=q;for(int q:mb)sb+=q;if(sa>=.99*n&&sb>=.99*n)z++;}
  with+=z>0;tot+=z;cnt.push_back(z);}
 sort(cnt.begin(),cnt.end());printf("%s: classes %d, sample %d | with at least one near copy among the other loops %d (%.0f%%) | near copies per loop: middle %d, mean %.1f, most %d | answers that are one and the same value on 99%% of the lists %d\n",v[1],C,smp,with,100.0*with/smp,cnt[cnt.size()/2],(double)tot/smp,cnt.back(),flat);}
