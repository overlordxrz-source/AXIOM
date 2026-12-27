// VIEWS1, the step law: g parts, h operations a part, s symbols; at a share e of (operation, place) an operation also throws a second part. Best-first by hidden parts right, both ends, memory. One line a world.
// usage: width G H S E WORLDS SEED
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; static u64 s0; static u64 rn(){u64 z=(s0+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static int rr(int n){return (int)(rn()%(u64)n);} static double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
int main(int c,char**v){int g=atoi(v[1]),h=atoi(v[2]),s=atoi(v[3]);double e=atof(v[4]);int W=atoi(v[5]);s0=strtoull(v[6],0,10)*7919+g*1000003+h*10007+s*101+(u64)(e*1000);int b=g*h,N=1,pw[8];for(int i=0;i<g;i++){pw[i]=N;N*=s;}
 int**F=malloc(b*sizeof*F),**pre=malloc(b*sizeof*F),**nx=malloc(b*sizeof*F);for(int o=0;o<b;o++){F[o]=malloc(4L*N);pre[o]=malloc(4L*N);nx[o]=malloc(4L*N);}
 int*Q=malloc(4L*N),*C=malloc(4L*N);unsigned char*seen=malloc(N);int**bk=malloc((g+1)*sizeof*bk);for(int i=0;i<=g;i++)bk[i]=malloc(4L*N);
 for(int w=0;w<W;w++){for(int o=0;o<b;o++){int q=o/h,t[256];for(int i=0;i<s;i++)t[i]=i;for(int i=s-1;i>0;i--){int j=rr(i+1),x=t[i];t[i]=t[j];t[j]=x;}
   for(int x=0;x<N;x++){int a=x/pw[q]%s,y=x+(t[a]-a)*pw[q];if(rd()<e){int z=(q+1+rr(g-1))%g,u=x/pw[z]%s,n=(u+1+rr(s-1))%s;y+=(n-u)*pw[z];}F[o][x]=y;}
   for(int x=0;x<N;x++)pre[o][x]=-1;for(int x=N-1;x>=0;x--){nx[o][x]=pre[o][F[o][x]];pre[o][F[o][x]]=x;}}
  int st=rr(N),goal,hd=0,tl=0;memset(seen,0,N);Q[tl++]=st;seen[st]=1;while(hd<tl){int x=Q[hd++];for(int o=0;o<b;o++){int y=F[o][x];if(!seen[y]){seen[y]=1;Q[tl++]=y;}}}
  if(tl<N/20){w--;continue;}goal=Q[1+rr(tl-1)];
  long mem=0,vw=0,two=0;memset(seen,0,N);hd=tl=0;Q[tl++]=st;seen[st]=1;while(1){int x=Q[hd++];for(int o=0;o<b;o++){int y=F[o][x];mem++;if(y==goal)goto m1;if(!seen[y]){seen[y]=1;Q[tl++]=y;}}}m1:;
  int H[9]={0},T[9]={0},low=g;long bylow[9]={0};memset(seen,0,N);seen[st]=1;bk[0][T[0]++]=st;while(1){int k=g;while(k>=0&&H[k]==T[k])k--;if(k<0){vw=-1;break;}int x=bk[k][H[k]++];bylow[k]++;for(int o=0;o<b;o++){int y=F[o][x];vw++;if(y==goal)goto m2;if(!seen[y]){seen[y]=1;int r=0;for(int i=0;i<g;i++)r+=y/pw[i]%s==goal/pw[i]%s;bk[r][T[r]++]=y;}}}m2:;
  memset(seen,0,N);int ha=0,ta=0,hc=0,tc=0;Q[ta++]=st;C[tc++]=goal;seen[st]=1;seen[goal]=2;while(1){int fa=ta-ha,fc=tc-hc;if(!fa&&!fc){two=-1;break;}if(fa&&(!fc||fa<=fc)){int x=Q[ha++];for(int o=0;o<b;o++){int y=F[o][x];two++;if(seen[y]==2)goto m3;if(!seen[y]){seen[y]=1;Q[ta++]=y;}}}else{int x=C[hc++];for(int o=0;o<b;o++){two++;for(int y=pre[o][x];y>=0;y=nx[o][y]){if(seen[y]==1)goto m3;if(!seen[y]){seen[y]=2;C[tc++]=y;}}}}}m3:;
  (void)low;printf("%d %d %d %g %d mem %ld two %ld view %ld left",g,h,s,e,w,mem,two,vw);for(int k=0;k<=g;k++)printf(" %ld",bylow[k]);printf("\n");fflush(stdout);}
 return 0;}
