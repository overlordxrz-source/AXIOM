// GATES1: exact formula sizes of all 65,536 functions of four inputs, with one helper kind h (up to 3 inputs). AND/OR over literals and constants, inversion free, each gate or helper use costs 1.
// g++ -O2 -o scratch/gates/n4 experiments/gates/n4.cpp ; scratch/gates/n4 H   (H = truth table 0..255 of the helper, or -1 for none) prints 65,536 sizes
#include <cstdio>
#include <cstdlib>
#include <vector>
typedef unsigned U; using namespace std;
int main(int c,char**v){ int H=atoi(v[1]); const U M=65535; U X[4]={0xAAAA,0xCCCC,0xF0F0,0xFF00}; vector<int> L(65536,-1); vector<vector<U>> S(1); 
  auto put=[&](U f,int g,vector<U>&n){ if(L[f]<0){L[f]=g;n.push_back(f);} f=M^f; if(L[f]<0){L[f]=g;n.push_back(f);} };
  put(0,0,S[0]); for(U x:X) put(x,0,S[0]); size_t tot=S[0].size();
  auto h=[&](U a,U b,U d){ U r=0; for(int i=0;i<8;i++) if(H>>i&1) r|=((i&1)?a:~a)&((i&2)?b:~b)&((i&4)?d:~d); return r&M; };
  for(int g=1;tot<65536&&g<40;g++){ vector<U> n; 
    for(int a=0;2*a<=g-1;a++){ int b=g-1-a; for(U x:S[a]) for(U y:S[b]) put(x&y,g,n); }          // OR comes with the complements
    if(H>=0) for(int a=0;a<=g-1;a++) for(int b=0;a+b<=g-1;b++){ int d=g-1-a-b; for(U x:S[a]) for(U y:S[b]) for(U z:S[d]){ U f=h(x,y,z); if(L[f]<0) put(f,g,n);} }
    tot+=n.size(); S.push_back(n); }
  for(int f=0;f<65536;f++) printf("%d\n",L[f]); }
