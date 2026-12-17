/* X6 reuse: the frozen X6 switch finder (x6_switch.c, unchanged there) plus a memory of one remembered block pattern, used on every other start, and a stop at a target length.
   Search for the shortest account: position per symbol, two row and two column groups, per block an op (undo on x, on y) and a shift. Integers only. */
#include <string.h>
#include <math.h>
#include <stdint.h>
#define N 48
#define M(a) ((((a)%N)+N)%N)
static uint64_t S; static uint32_t rnd(uint32_t k){S^=S<<13;S^=S>>7;S^=S<<17;return (uint32_t)((S>>20)%k);}
static const int SA[4]={1,1,-1,-1},SB[4]={1,-1,1,-1};
typedef struct{int f[N],r[N],c[N],op[2][2],sh[2][2];}St;
static int n;static const int*X,*Y,*Z;static int inc[N][3*N*N/2],ni[N];
static int hits(const St*s,double*cred){int cnt[N]={0},h=0;for(int i=0;i<N;i++)cnt[s->f[i]]++;double q=0;for(int e=0;e<n;e++){int i=s->r[X[e]],j=s->c[Y[e]];if(M(SA[s->op[i][j]]*s->f[X[e]]+SB[s->op[i][j]]*s->f[Y[e]]+s->sh[i][j])==s->f[Z[e]]){h++;q+=1.0/cnt[s->f[Z[e]]];}}*cred=q;return h;}
static double cost(const St*s){ /* bits beyond the bare law x+y */
 int dr=0,dc=0;for(int j=0;j<2;j++)if(s->op[0][j]!=s->op[1][j]||s->sh[0][j]!=s->sh[1][j])dr=1;for(int i=0;i<2;i++)if(s->op[i][0]!=s->op[i][1]||s->sh[i][0]!=s->sh[i][1])dc=1;
 double b=0;if(dr)b+=N;if(dc)b+=N;for(int i=0;i<=dr;i++)for(int j=0;j<=dc;j++){b+=2;if(s->op[i][j])b+=2;if(s->sh[i][j])b+=log2(N);}return b;}
static void blocks(St*s){static int v[2][2][4][N];memset(v,0,sizeof v);for(int e=0;e<n;e++){int i=s->r[X[e]],j=s->c[Y[e]],a=s->f[X[e]],b=s->f[Y[e]],t=s->f[Z[e]];for(int o=0;o<4;o++)v[i][j][o][M(t-SA[o]*a-SB[o]*b)]++;}
 for(int i=0;i<2;i++)for(int j=0;j<2;j++){int bo=0,bs=0;double bv=-1;for(int o=0;o<4;o++)for(int k=0;k<N;k++){double q=v[i][j][o][k]-(o?.4:0)-(k?1.:0);if(q>bv){bv=q;bo=o;bs=k;}}s->op[i][j]=bo;s->sh[i][j]=bs;}}
static void polish(St*s,int sweeps){for(int it=0;it<sweeps;it++){blocks(s);int ch=0;for(int q=0;q<N;q++){int w=(q*7+it*5)%N;static int vx[2][N],vy[2][N],vz[N];memset(vx,0,sizeof vx);memset(vy,0,sizeof vy);memset(vz,0,sizeof vz);
  for(int u=0;u<ni[w];u++){int e=inc[w][u],x=X[e],y=Y[e],z=Z[e],k=(x==w)+(y==w)+(z==w);if(k!=1)continue;if(x==w){for(int i=0;i<2;i++){int o=s->op[i][s->c[y]];vx[i][M(SA[o]*(s->f[z]-SB[o]*s->f[y]-s->sh[i][s->c[y]]))]++;}}else if(y==w){for(int j=0;j<2;j++){int o=s->op[s->r[x]][j];vy[j][M(SB[o]*(s->f[z]-SA[o]*s->f[x]-s->sh[s->r[x]][j]))]++;}}else{int i=s->r[x],j=s->c[y],o=s->op[i][j];vz[M(SA[o]*s->f[x]+SB[o]*s->f[y]+s->sh[i][j])]++;}}
  int bi=s->r[w],bj=s->c[w],bk=s->f[w],bv=vx[bi][bk]+vy[bj][bk]+vz[bk],old=bv;for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<N;k++){int v=vx[i][k]+vy[j][k]+vz[k];if(v>bv){bv=v;bi=i;bj=j;bk=k;}}
  if(bv>old){s->r[w]=bi;s->c[w]=bj;s->f[w]=bk;ch++;}}if(!ch)break;}blocks(s);}
/* grow: place two symbols, then repeatedly the symbol with the clearest vote; `two` lets each entry vote with and without undo on y */
static void grow(St*s,int two){static int V[N][N];int known[N]={0},todo[2],nt=2;static char done[N*N];memset(V,0,sizeof V);memset(done,0,n);memset(s,0,sizeof*s);static const int v0[10]={1,2,3,4,6,8,12,16,24,1};
 int e=rnd(n),s0=X[e],s1=Y[e];if(s0==s1)s1=(s0+1+rnd(N-1))%N;s->f[s0]=v0[rnd(10)];s->f[s1]=rnd(N);todo[0]=s0;todo[1]=s1;int placed=0;
 while(1){for(int t=0;t<nt;t++){int w=todo[t];known[w]=1;placed++;for(int u=0;u<ni[w];u++){int e=inc[w][u];if(done[e])continue;int x=X[e],y=Y[e],z=Z[e];int kx=known[x],ky=known[y],kz=known[z];
    for(int o=0;o<(two?2:1);o++){int b=SB[o];if(kx&&ky&&!kz){V[z][M(s->f[x]+b*s->f[y])]++;done[e]=1;}else if(kx&&kz&&!ky){V[y][M(b*(s->f[z]-s->f[x]))]++;done[e]=1;}else if(ky&&kz&&!kx){V[x][M(s->f[z]-b*s->f[y])]++;done[e]=1;}}}}
  if(placed>=N)break;int bq=-1,bk=0;double bm=-1;for(int q=0;q<N;q++)if(!known[q]){int a=0,b=0,k=0;for(int i=0;i<N;i++){if(V[q][i]>a){b=a;a=V[q][i];k=i;}else if(V[q][i]>b)b=V[q][i];}double m=a-.5*b;if(m>bm){bm=m;bq=q;bk=k;}}s->f[bq]=bk;todo[0]=bq;nt=1;}}
static void groups(St*s,int two){for(int w=0;w<N;w++){int h[2]={0,0};for(int u=0;u<ni[w];u++){int e=inc[w][u];if(X[e]!=w)continue;for(int o=0;o<2;o++)h[o]+=M(s->f[w]+SB[o]*s->f[Y[e]])==s->f[Z[e]];}s->r[w]=two?h[1]>h[0]:rnd(2);s->c[w]=rnd(2);}}

/* ---- memory: a remembered 2x2 pattern of (op, shift), no symbols, no groups ---- */
static int MO[2][2],MS[2][2];
static void growm(St*s){ /* like grow, but every entry votes under each distinct rule of the pattern (and the plain law) */
 int ro[5],rs[5],nr=1;ro[0]=0;rs[0]=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++){int k,dup=0;for(k=0;k<nr;k++)if(ro[k]==MO[i][j]&&rs[k]==MS[i][j])dup=1;if(!dup){ro[nr]=MO[i][j];rs[nr]=MS[i][j];nr++;}}
 static int V[N][N];int known[N]={0},todo[2],nt=2;static char done[N*N];memset(V,0,sizeof V);memset(done,0,n);memset(s,0,sizeof*s);static const int v0[10]={1,2,3,4,6,8,12,16,24,1};
 int e=rnd(n),s0=X[e],s1=Y[e];if(s0==s1)s1=(s0+1+rnd(N-1))%N;s->f[s0]=v0[rnd(10)];s->f[s1]=rnd(N);todo[0]=s0;todo[1]=s1;int placed=0;
 while(1){for(int t=0;t<nt;t++){int w=todo[t];known[w]=1;placed++;for(int u=0;u<ni[w];u++){int e=inc[w][u];if(done[e])continue;int x=X[e],y=Y[e],z=Z[e];int kx=known[x],ky=known[y],kz=known[z];
    for(int k=0;k<nr;k++){int a=SA[ro[k]],b=SB[ro[k]],h=rs[k];if(kx&&ky&&!kz){V[z][M(a*s->f[x]+b*s->f[y]+h)]++;done[e]=1;}else if(kx&&kz&&!ky){V[y][M(b*(s->f[z]-a*s->f[x]-h))]++;done[e]=1;}else if(ky&&kz&&!kx){V[x][M(a*(s->f[z]-b*s->f[y]-h))]++;done[e]=1;}}}}
  if(placed>=N)break;int bq=-1,bk=0;double bm=-1;for(int q=0;q<N;q++)if(!known[q]){int a=0,b=0,k=0;for(int i=0;i<N;i++){if(V[q][i]>a){b=a;a=V[q][i];k=i;}else if(V[q][i]>b)b=V[q][i];}double m=a-.5*b;if(m>bm){bm=m;bq=q;bk=k;}}s->f[bq]=bk;todo[0]=bq;nt=1;}}
static void fitgroups(St*s){ /* blocks fixed to the pattern; each symbol picks its row group and column group by the entries it explains; three rounds */
 memcpy(s->op,MO,sizeof MO);memcpy(s->sh,MS,sizeof MS);for(int w=0;w<N;w++){s->r[w]=rnd(2);s->c[w]=rnd(2);}
 for(int it=0;it<3;it++)for(int w=0;w<N;w++){int hr[2]={0,0},hc[2]={0,0};for(int u=0;u<ni[w];u++){int e=inc[w][u],x=X[e],y=Y[e];for(int g=0;g<2;g++){
   if(x==w){int o=s->op[g][s->c[y]];hr[g]+=M(SA[o]*s->f[x]+SB[o]*s->f[y]+s->sh[g][s->c[y]])==s->f[Z[e]];}
   if(y==w){int o=s->op[s->r[x]][g];hc[g]+=M(SA[o]*s->f[x]+SB[o]*s->f[y]+s->sh[s->r[x]][g])==s->f[Z[e]];}}}
  if(hr[1]!=hr[0])s->r[w]=hr[1]>hr[0];if(hc[1]!=hc[0])s->c[w]=hc[1]>hc[0];}}
double search_mem(int n_,const int*x,const int*y,const int*z,uint64_t seed,int starts,int kicks,const int*pat,int usemem,double target,int*out,double*info){n=n_;X=x;Y=y;Z=z;S=seed*2654435761u+88172645463325252ull;memset(ni,0,sizeof ni);for(int e=0;e<n;e++){inc[x[e]][ni[x[e]]++]=e;if(y[e]!=x[e])inc[y[e]][ni[y[e]]++]=e;if(z[e]!=x[e]&&z[e]!=y[e])inc[z[e]][ni[z[e]]++]=e;}
 if(usemem){memcpy(MO,pat,sizeof MO);memcpy(MS,pat+4,sizeof MS);}
 St best,s,p;double bl=1e18,c;int at=-1,t,mems=0;
 for(t=0;t<starts+kicks;t++){if(t<starts){if(usemem&&(t&1)){if(usemem==2){int fr=rnd(2),fc=rnd(2);for(int i=0;i<2;i++)for(int j=0;j<2;j++)MS[i][j]=pat[4+2*(i^fr)+(j^fc)];}growm(&s);fitgroups(&s);polish(&s,8);mems++;}else{int two=usemem?(t>>1)&1:t&1;grow(&s,two);groups(&s,two);polish(&s,8);}}
  else{s=best;int d=1+rnd(N-1);if(rnd(2)){int i=rnd(2),j=rnd(2);if(best.sh[i][j])d=best.sh[i][j];}int pr=rnd(3)==0?100:10+rnd(50);for(int w=0;w<N;w++)if((int)rnd(100)<pr){s.f[w]=M(s.f[w]+((int)rnd(3)-1)*d);if(rnd(3)==0){s.r[w]=rnd(2);s.c[w]=rnd(2);}}polish(&s,25);}
  hits(&s,&c);if(t<starts&&c>.3*n){polish(&s,25);hits(&s,&c);}
  double l=(n-c)*log2(N)+cost(&s);if(l<bl){bl=l;best=s;at=t;}
  p=s;memset(p.r,0,sizeof p.r);memset(p.c,0,sizeof p.c);polish(&p,0);hits(&p,&c);l=(n-c)*log2(N)+cost(&p);if(l<bl){bl=l;best=p;at=t;}
  if(bl<=target+1e-6){t++;break;}}
 hits(&best,&c);memcpy(out,&best,sizeof best);info[0]=c;info[1]=cost(&best);info[2]=at;info[3]=t;info[4]=mems;return bl;}
double search(int n_,const int*x,const int*y,const int*z,uint64_t seed,int starts,int kicks,int*out,double*info){n=n_;X=x;Y=y;Z=z;S=seed*2654435761u+88172645463325252ull;memset(ni,0,sizeof ni);for(int e=0;e<n;e++){inc[x[e]][ni[x[e]]++]=e;if(y[e]!=x[e])inc[y[e]][ni[y[e]]++]=e;if(z[e]!=x[e]&&z[e]!=y[e])inc[z[e]][ni[z[e]]++]=e;}
 St best,s,p;double bl=1e18,c;int at=-1;
 for(int t=0;t<starts+kicks;t++){if(t<starts){int two=t&1;grow(&s,two);groups(&s,two);polish(&s,8);}
  else{s=best;int d=1+rnd(N-1);if(rnd(2)){int i=rnd(2),j=rnd(2);if(best.sh[i][j])d=best.sh[i][j];}int pr=rnd(3)==0?100:10+rnd(50);for(int w=0;w<N;w++)if((int)rnd(100)<pr){s.f[w]=M(s.f[w]+((int)rnd(3)-1)*d);if(rnd(3)==0){s.r[w]=rnd(2);s.c[w]=rnd(2);}}polish(&s,25);}
  hits(&s,&c);if(t<starts&&c>.3*n){polish(&s,25);hits(&s,&c);}
  double l=(n-c)*log2(N)+cost(&s);if(l<bl){bl=l;best=s;at=t;}
  /* a simpler story: same map, one group, plain law */ p=s;memset(p.r,0,sizeof p.r);memset(p.c,0,sizeof p.c);polish(&p,0);hits(&p,&c);l=(n-c)*log2(N)+cost(&p);if(l<bl){bl=l;best=p;at=t;}}
 hits(&best,&c);memcpy(out,&best,sizeof best);info[0]=c;info[1]=cost(&best);info[2]=at;return bl;}
double account(int n_,const int*x,const int*y,const int*z,const int*st,double*info){n=n_;X=x;Y=y;Z=z;St s;memcpy(&s,st,sizeof s);double c;hits(&s,&c);info[0]=c;info[1]=cost(&s);return (n-c)*log2(N)+cost(&s);}
