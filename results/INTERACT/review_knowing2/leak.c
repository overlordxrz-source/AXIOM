// cheapest leak: over all L (given by complement columns) the fewest rows whose span (row = (u,1)) contains (0..0,1) on the columns outside L
#include <stdint.h>
#include <string.h>
typedef int64_t I; static const I P=2147483647LL;
static I inv(I a){I r=1,e=P-2;a%=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
static int s,c,T; static I pt[80][16]; static I B[12][16]; static int pv[12]; static long cnt; 
static void dfs(int from,int depth){
  for(int k=from;k<s;k++){ I v[16]; memcpy(v,pt[k],sizeof(I)*(c+1));
    for(int j=0;j<depth;j++){I f=v[pv[j]]; if(f) for(int x=0;x<=c;x++) v[x]=(v[x]+(P-f)*B[j][x])%P;}
    int p=-1; for(int x=0;x<c;x++) if(v[x]){p=x;break;}
    if(p<0){ if(v[c] && depth+1==T) cnt++; continue; }
    if(depth+1<T){ I iv=inv(v[p]); for(int x=0;x<=c;x++) B[depth][x]=v[x]*iv%P; pv[depth]=p; dfs(k+1,depth+1);} } }
// W: S x m matrix mod P; Ls: nL masks of facts IN L. returns min t<=tmax, 0 if none; *num = number of (L,subset) at that t
int leak(int S,int m,const I*W,int nL,const int*Ls,int tmax,long*num){
  for(T=1;T<=tmax;T++){ cnt=0;
    for(int l=0;l<nL;l++){ s=S;c=0; int col[16]; for(int i=0;i<m;i++) if(!(Ls[l]>>i&1)) col[c++]=i;
      for(int k=0;k<S;k++){for(int x=0;x<c;x++)pt[k][x]=W[k*m+col[x]];pt[k][c]=1;}
      dfs(0,0);}
    if(cnt){*num=cnt;return T;} }
  *num=0;return 0;}
