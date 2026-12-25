// Own exact numbers by plain enumeration.  stdin: KEEP, number of companions C, group of each, number of loops, for each loop: weight, number of pairs, pairs (raw companions).
// Prints: fewest loops left over all choices of KEEP pairs (grouped), of KEEP groups; largest number of loops with pairwise no common raw pair (own branch and bound, no integer program)
#include <cstdio>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <cstdint>
using namespace std; typedef uint64_t u; int best; vector<set<pair<int,int>>> L; vector<vector<char>> cl;
void rec(vector<int> cand,int sz){if(sz+(int)cand.size()<=best)return;if(cand.empty()){best=sz;return;}  // independent set: colour bound by greedy cliques
 vector<vector<int>> q;for(int x:cand){bool in=false;for(auto&k:q){bool all=true;for(int y:k)if(!cl[x][y]){all=false;break;}if(all){k.push_back(x);in=true;break;}}if(!in)q.push_back({x});}
 if(sz+(int)q.size()<=best)return;int x=cand[0],m=1<<30;for(int y:cand){int d=0;for(int z:cand)d+=cl[y][z];if(d<m){m=d;x=y;}}
 // branch: some member of the clash neighbourhood of x (x included) is in a best solution
 vector<int> nb;for(int y:cand)if(cl[x][y])nb.push_back(y);vector<int> rest=cand;for(int y:nb){vector<int> n;for(int z:rest)if(!cl[y][z])n.push_back(z);rec(n,sz+1);rest.erase(find(rest.begin(),rest.end(),y));if(sz+(int)rest.size()<=best)return;}}
int main(){int K,C,N;scanf("%d %d",&K,&C);vector<int>g(C);for(int&x:g)scanf("%d",&x);scanf("%d",&N);vector<int>w(N);vector<set<pair<int,int>>>P(N);set<pair<int,int>>pp;set<int>ee;for(int i=0;i<N;i++){int k;scanf("%d %d",&w[i],&k);set<pair<int,int>>raw;while(k--){int a,b;scanf("%d %d",&a,&b);if(a>b)swap(a,b);raw.insert({a,b});int x=min(g[a],g[b]),y=max(g[a],g[b]);P[i].insert({x,y});pp.insert({x,y});ee.insert(x);ee.insert(y);}L.push_back(raw);}
 auto enumr=[&](int n,auto served)->long{if(n<=K)return 0;long tot=0;for(int x:w)tot+=x;long mx=-1;u c=(1ull<<K)-1;while(c<(1ull<<n)){mx=max(mx,served(c));u t=c|(c-1);c=(t+1)|(((~t&-~t)-1)>>(__builtin_ctzll(c)+1));}return tot-mx;};
 vector<pair<int,int>>pv(pp.begin(),pp.end());vector<int>ev(ee.begin(),ee.end());vector<u>pm(N,0);vector<vector<u>>em(N);for(int i=0;i<N;i++)for(auto p:P[i]){pm[i]|=1ull<<(lower_bound(pv.begin(),pv.end(),p)-pv.begin());em[i].push_back((1ull<<(lower_bound(ev.begin(),ev.end(),p.first)-ev.begin()))|(1ull<<(lower_bound(ev.begin(),ev.end(),p.second)-ev.begin())));}
 long a=pv.size()>30?-1:enumr(pv.size(),[&](u c){long s=0;for(int i=0;i<N;i++)if(pm[i]&c)s+=w[i];return s;});long b=ev.size()>30?-1:enumr(ev.size(),[&](u c){long s=0;for(int i=0;i<N;i++)for(u m:em[i])if((m&c)==m){s+=w[i];break;}return s;});
 sort(L.begin(),L.end());L.erase(unique(L.begin(),L.end()),L.end());int n=L.size();cl.assign(n,vector<char>(n,0));for(int i=0;i<n;i++)for(int j=0;j<n;j++){if(i==j){cl[i][j]=1;continue;}for(auto&p:L[i])if(L[j].count(p)){cl[i][j]=1;break;}}vector<int>all(n);for(int i=0;i<n;i++)all[i]=i;best=0;rec(all,0);printf("%ld %ld %d %zu %zu\n",a,b,best,pv.size(),ev.size());}
