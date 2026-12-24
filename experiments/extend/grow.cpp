// How fast does a language of one-place functions on Z_p grow, equal functions merged? Leaves: u and all constants (1 word each). Operations: + (1 word, two places) and k unknown one-place tables (1 word each).
// ./grow P K MAXSIZE SEED TIMES : per size: combinations tried so far, different functions so far. TIMES=1 adds x.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <unordered_set>
#include <vector>
using namespace std; typedef array<uint8_t,31> F; struct H{size_t operator()(const F&f)const{uint64_t h=1469598103934665603ull;for(auto x:f){h^=x;h*=1099511628211ull;}return h^(h>>29);}};
int main(int c,char**v){int P=atoi(v[1]),K=atoi(v[2]),M=atoi(v[3]);mt19937_64 g(atoi(v[4]));int T=c>5?atoi(v[5]):0;vector<F>t(K);for(auto&f:t){f.fill(0);for(int i=0;i<P;i++)f[i]=g()%P;}
 unordered_set<F,H>S;vector<vector<F>>L(M+1);auto add=[&](const F&f,int n){if(S.insert(f).second)L[n].push_back(f);};F f;f.fill(0);for(int i=0;i<P;i++)f[i]=i;add(f,1);for(int k=0;k<P;k++){f.fill(0);for(int i=0;i<P;i++)f[i]=k;add(f,1);}
 long long comb=0;printf("tables %d times %d | size 1 different %zu\n",K,T,S.size());
 for(int n=2;n<=M;n++){for(auto&t1:t)for(auto&a:L[n-1]){comb++;F r;r.fill(0);for(int i=0;i<P;i++)r[i]=t1[a[i]];add(r,n);}
  for(int i=1;i<n-1;i++){int j=n-1-i;if(j<i)break;for(size_t x=0;x<L[i].size();x++)for(size_t y=(i==j?x:0);y<L[j].size();y++){auto&a=L[i][x];auto&b=L[j][y];comb++;F r;r.fill(0);for(int q=0;q<P;q++)r[q]=(a[q]+b[q])%P;add(r,n);if(T){comb++;for(int q=0;q<P;q++)r[q]=a[q]*b[q]%P;add(r,n);}}}
  printf("size %d new %zu | different so far %zu | combinations so far %lld\n",n,L[n].size(),S.size(),comb);fflush(stdout);if(L[n].empty()&&n>4&&L[n-1].empty())break;if(S.size()>12000000||comb>1500000000)break;}}
