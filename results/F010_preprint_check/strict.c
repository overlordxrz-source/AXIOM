// Minimax value of the reading game from its DEFINITION, by backward induction over transcripts.
// prices on grid {0..N}/N. mode 0: hidden prices range over ALL grid completions, t over grid {0..NT}/NT.
// mode 1: hidden prices over vertices of the consistent polytope (loss is convex in a), t exact (det) / 40 points per gap (rand).
// The paper's run formula is not used anywhere.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int n,K,N,NT,mode; double lam[10];
#define ML 4000
static double L[ML][10]; int nl; static double C[ML][10];
static double loss(const double*a,int j,double t){double s=0;for(int i=1;i<=n;i++){if(i<=j){if(a[i]>t)s+=lam[i]*(a[i]-t);}else if(a[i]<t)s+=lam[i]*(t-a[i]);}return s;}
// matrix game: slots minimise; rows = lists. max sum x s.t. (C+1)x<=1
static double game(){ static double T[ML][24]; int m=nl,c=n+1; static int bas[ML];
  if(m==1){double b=1e9;for(int j=0;j<c;j++)if(C[0][j]<b)b=C[0][j];return b;}
  int w=c+1; // condensed tableau: nonbasic columns c, rhs
  int nb[10]; for(int j=0;j<c;j++)nb[j]=j; for(int i=0;i<m;i++){bas[i]=c+i;for(int j=0;j<c;j++)T[i][j]=C[i][j]+1;T[i][c]=1;}
  double z[12]; for(int j=0;j<c;j++)z[j]=1; z[c]=0;
  for(int it=0;it<500;it++){ int e=-1;int best=1<<30; for(int j=0;j<c;j++)if(z[j]>1e-12&&nb[j]<best){best=nb[j];e=j;} if(e<0)break;
    int r=-1;double rt=1e300;for(int i=0;i<m;i++)if(T[i][e]>1e-12){double q=T[i][c]/T[i][e];if(q<rt-1e-14||(q<=rt+1e-14&&r>=0&&bas[i]<bas[r])){rt=q;r=i;}}
    if(r<0){printf("unbounded\n");exit(1);}
    double p=T[r][e]; for(int j=0;j<=c;j++)if(j!=e)T[r][j]/=p; T[r][e]=1/p;
    for(int i=0;i<m;i++)if(i!=r){double f=T[i][e];if(f==0)continue;for(int j=0;j<=c;j++)if(j!=e)T[i][j]-=f*T[r][j];T[i][e]=-f/p;}
    double f=z[e];for(int j=0;j<=c;j++)if(j!=e)z[j]-=f*T[r][j];z[e]=-f/p; int tmp=nb[e];nb[e]=bas[r];bas[r]=tmp; }
  return 1/(-z[c])-1; }
static void val_at(double t,double*d,double*r,int dor){ for(int k=0;k<nl;k++)for(int j=0;j<=n;j++)C[k][j]=loss(L[k],j,t);
  double b=1e9;for(int j=0;j<=n;j++){double m=0;for(int k=0;k<nl;k++)if(C[k][j]>m)m=C[k][j];if(m<b)b=m;} if(b>*d)*d=b;
  if(dor){double g=game(); if(g>*r)*r=g;} }
static void rec(int i,const int*obs,int*cur){ if(i>n){for(int k=1;k<=n;k++)L[nl][k]=cur[k]/(double)N; nl++; if(nl>=ML){puts("too many");exit(1);} return;}
  int lo=i>1?cur[i-1]+1:0; if(obs[i]>=0){if(obs[i]<lo)return;cur[i]=obs[i];rec(i+1,obs,cur);return;}
  int hi=N;for(int k=i+1;k<=n;k++)if(obs[k]>=0){hi=obs[k];break;}
  if(mode==0){for(int v=lo;v<=hi;v++){cur[i]=v;rec(i+1,obs,cur);}}
  else {cur[i]=lo;rec(i+1,obs,cur);if(hi>lo){cur[i]=hi;rec(i+1,obs,cur);}} }
static void final(const int*obs,double*d,double*r){ int cur[10];nl=0;rec(1,obs,cur);*d=0;*r=0;if(!nl){*d=*r=-1;return;}
  if(mode==0){for(int k=0;k<=NT;k++)val_at(k/(double)NT,d,r,1);return;}
  int g[12],m=0;g[m++]=0;for(int i=1;i<=n;i++)if(obs[i]>g[m-1])g[m++]=obs[i];if(g[m-1]<N)g[m++]=N;
  for(int s=0;s+1<m;s++){double a=g[s]/(double)N,b=g[s+1]/(double)N; for(int k=0;k<=40;k++)val_at(a+(b-a)*k/40.,d,r,1);
    // exact det: crossings of the lines c_a(j,.) on [a,b]
    int q=0;static double u[ML*8],v[ML*8];for(int k=0;k<nl;k++)for(int j=0;j<=n;j++){double p=loss(L[k],j,a),w=loss(L[k],j,b);int dup=0;for(int x=0;x<q;x++)if(fabs(u[x]-p)<1e-15&&fabs(v[x]-w)<1e-15)dup=1;if(!dup){u[q]=p;v[q++]=w;}}
    for(int x=0;x<q;x++)for(int y=0;y<x;y++){double A=u[x]-u[y],B=v[x]-v[y];if(A*B<0){double th=A/(A-B),dummy=0;val_at(a+(b-a)*th,d,&dummy,0);}} } }
double *W[2][1<<8]; long pw[10];
static long idx(int mask,const int*o){long s=0;for(int i=1;i<=n;i++)if(mask>>(i-1)&1)s=s*(N+1)+o[i];return s;}
static void fill(int mask,int i,int*o,int pc){ if(i>n){ long x=idx(mask,o);
    if(pc==K){final(o,&W[0][mask][x],&W[1][mask][x]);return;}
    double b0=1e9,b1=1e9;for(int q=1;q<=n;q++)if(!(mask>>(q-1)&1)){int lo=0,hi=N;for(int k=q-1;k>=1;k--)if(o[k]>=0){lo=o[k];break;}for(int k=q+1;k<=n;k++)if(o[k]>=0){hi=o[k];break;}
      double m0=0,m1=0;for(int v=lo;v<=hi;v++){o[q]=v;long y=idx(mask|1<<(q-1),o);double p=W[0][mask|1<<(q-1)][y],r=W[1][mask|1<<(q-1)][y];if(p>m0)m0=p;if(r>m1)m1=r;}o[q]=-1;
      if(pc==0)printf("   first query %d: det %.9f  rand %.9f\n",q,m0,m1);
      if(m0<b0)b0=m0;if(m1<b1)b1=m1;}
    W[0][mask][x]=b0;W[1][mask][x]=b1;return;}
  if(mask>>(i-1)&1){int lo=0;for(int k=i-1;k>=1;k--)if(o[k]>=0){lo=o[k];break;}for(int v=lo;v<=N;v++){o[i]=v;fill(mask,i+1,o,pc);}o[i]=-1;}else fill(mask,i+1,o,pc);}
int main(int c,char**v){n=atoi(v[1]);K=atoi(v[2]);N=atoi(v[3]);NT=atoi(v[4]);mode=atoi(v[5]);for(int i=1;i<=n;i++)lam[i]=pow(2,-(i+1));
  printf("n=%d K=%d N=%d NT=%d mode=%d\n",n,K,N,NT,mode);
  for(int pc=K;pc>=0;pc--)for(int mask=0;mask<1<<n;mask++)if(__builtin_popcount(mask)==pc){long s=1;for(int k=0;k<pc;k++)s*=N+1;for(int h=0;h<2;h++)W[h][mask]=calloc(s,8);int o[10];memset(o,-1,sizeof o);fill(mask,1,o,pc);}
  double a=W[0][0][0],b=W[1][0][0];printf("  VALUE det %.10f (1/x=%.7f)   rand %.10f (1/x=%.7f)\n",a,1/a,b,1/b);return 0;}
