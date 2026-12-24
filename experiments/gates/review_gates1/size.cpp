// own exact size routine. args: H opcost litcost constcost  -> binary 65536 bytes. cost = op per node + leaf costs. AND/OR of literals/constants + helper H.
// Every size level c: (1) and/or pairs, (2) helper triples. Helper split: if h(x,y,z)=u(v(x,y),z) for some choice of z, inner v deduplicated.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
using namespace std; typedef unsigned U; const U M=65535;
int L[65536]; vector<vector<U>> S;
int main(int c,char**v){int H=atoi(v[1]),op=atoi(v[2]),lit=atoi(v[3]),con=atoi(v[4]); U X[4]={0xAAAA,0xCCCC,0xF0F0,0xFF00};
 for(int&i:L)i=-1; S.assign(80,{}); size_t tot=0;
 auto put=[&](U f,int g){f&=M; if(L[f]<0){L[f]=g;L[M^f]=g;S[g].push_back(f);S[g].push_back(M^f);tot+=2;}};
 // find split
 int split=-1,zb=0; int inner=0,uA=0; // per z variable: rows A=h|z=1, B=h|z=0 as 4-bit functions of other two
 int nd=0; if(H>=0) for(int b=0;b<3;b++){bool d=false;for(int i=0;i<8;i++) if(((H>>i)^(H>>(i^(1<<b))))&1)d=true; nd+=d;}
 int rows[3][2]; if(H>=0) for(int b=0;b<3;b++){int o[2],k=0;for(int j=0;j<3;j++)if(j!=b)o[k++]=j; for(int z=0;z<2;z++){int r=0;for(int j=0;j<4;j++){int i=(z<<b)|((j&1)<<o[0])|((j>>1)<<o[1]); r|=((H>>i)&1)<<j;} rows[b][z]=r;}
   auto cst=[](int r){return r==0||r==15;}; int A=rows[b][1],B=rows[b][0]; if(split<0&&nd==3&&(cst(A)||cst(B)||A==(15^B))) split=b; }
 auto f2=[&](int t,U a,U b){U r=0; if(t&1)r|=~a&~b; if(t&2)r|=a&~b; if(t&4)r|=~a&b; if(t&8)r|=a&b; return r&M;};
 put(0,con); for(U x:X) put(x,lit); 
 vector<vector<U>> P(80); vector<char> seen(65536,0);
 if(con!=lit){} 
 for(int g=0;g<79&&tot<65536;g++){ int s=g-op; if(s<0) continue;
  for(int a=0;2*a<=s;a++){int b=s-a; for(size_t i=0;i<S[a].size();i++)for(size_t j=0;j<S[b].size();j++){put(S[a][i]&S[b][j],g);} }
  if(H>=0&&nd==2){ int b=0; for(;b<3;b++) if(rows[b][0]==rows[b][1])break; for(int a=0;a<=s;a++) for(size_t i=0;i<S[a].size();i++)for(size_t j=0;j<S[s-a].size();j++) put(f2(rows[b][0],S[a][i],S[s-a][j]),g); }
  if(H>=0&&nd==3&&split>=0){ int A=rows[split][1],B=rows[split][0]; int in=(A==0||A==15)?B:A; 
    for(int a=0;a<=s;a++) for(U x:S[a]) for(U y:S[s-a]){U q=f2(in,x,y); if(!seen[q]){seen[q]=1;P[s].push_back(q);}}
    auto val=[&](int r,U q){return r==0?0u:r==15?M:r==in?q:(M^q);};
    for(int a=0;a<=s;a++) for(size_t i=0;i<P[a].size();i++){U q=P[a][i],u=val(A,q),w=val(B,q); for(size_t j=0;j<S[s-a].size();j++){U z=S[s-a][j]; put((z&u)|(~z&w),g);} } }
  if(H>=0&&nd==3&&split<0){ for(int a=0;a<=s&&tot<65536;a++)for(int b=0;a+b<=s;b++){int d=s-a-b; if(S[d].empty())continue; for(size_t i=0;i<S[a].size();i++)for(size_t j=0;j<S[b].size();j++){U u=f2(rows[2][1],S[a][i],S[b][j]),w=f2(rows[2][0],S[a][i],S[b][j]); for(size_t k=0;k<S[d].size();k++){U z=S[d][k]; put((z&u)|(~z&w),g);} } } }
 }
 for(int f=0;f<65536;f++) putchar(L[f]); return tot!=65536; }
