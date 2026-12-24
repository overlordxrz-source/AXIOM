// GATES1, fast version for helpers that are two pair steps: T=1 "x and y and z", T=2 "x and (y or z)", T=3 "x xor y" (test against n4), T=0 none. Same sizes as n4: the inner pair is kept once, at its smallest cost.
#include <cstdio>
#include <cstdlib>
#include <vector>
typedef unsigned U; using namespace std;
int main(int c,char**v){ int T=atoi(v[1]); const U M=65535; U X[4]={0xAAAA,0xCCCC,0xF0F0,0xFF00}; vector<int> L(65536,-1),I(65536,-1); vector<vector<U>> S(1),P;
  auto put=[&](U f,int g,vector<U>&n){ if(L[f]<0){L[f]=g;n.push_back(f);} f=M^f; if(L[f]<0){L[f]=g;n.push_back(f);} };
  put(0,0,S[0]); for(U x:X) put(x,0,S[0]); size_t tot=S[0].size();
  for(int g=1;tot<65536&&g<40;g++){ vector<U> n,p; int s=g-1;                                     // p: inner pairs of total cost s
    for(int a=0;2*a<=s;a++) for(U x:S[a]) for(U y:S[s-a]){ put(x&y,g,n); if(T==3) put(x^y,g,n); U q=T==2?(x|y):(x&y); if((T==1||T==2)&&I[q]<0){I[q]=s;p.push_back(q);} }
    P.push_back(p); if(T==1||T==2) for(int a=0;a<=s;a++) for(U q:P[a]) for(U z:S[s-a]) put(q&z,g,n);
    tot+=n.size(); S.push_back(n); }
  for(int f=0;f<65536;f++) printf("%d\n",L[f]); }
