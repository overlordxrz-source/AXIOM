// own implementation of the mixed worlds of KNOWN_PIECES section 6, with rivals. usage: rivals P E WORLDS SEED
// a place is kept as hidden numbers u0,u1,u2; shown symbols = M u mod p. All costs are counted in looks (one fact: what one operation does at one place, forwards, or for the two-ended ways backwards).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define G 3
#define H 4
#define B 12
static uint64_t s0; static uint64_t rn(){uint64_t z=(s0+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static int rr(int n){return (int)(rn()%(uint64_t)n);}
static int p,NN; static int M[3][3],Ni[3][3],W2[3][3]; static int part[B],T[B][64],Tb[B][64];
static int modinv(int a){int r=1,e=p-2;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
static int inv(int A[3][3],int R[3][3]){int a[3][6];for(int i=0;i<3;i++)for(int j=0;j<3;j++){a[i][j]=A[i][j];a[i][3+j]=i==j;}
 for(int c=0;c<3;c++){int k=-1;for(int i=c;i<3;i++)if(a[i][c]){k=i;break;}if(k<0)return 0;for(int j=0;j<6;j++){int t=a[c][j];a[c][j]=a[k][j];a[k][j]=t;}int q=modinv(a[c][c]);for(int j=0;j<6;j++)a[c][j]=a[c][j]*q%p;for(int i=0;i<3;i++)if(i!=c){int f=a[i][c];for(int j=0;j<6;j++)a[i][j]=((a[i][j]-f*a[c][j])%p+p)%p;}}
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)R[i][j]=a[i][3+j];return 1;}
static void lot(int A[3][3],int R[3][3]){for(;;){for(int i=0;i<3;i++)for(int j=0;j<3;j++)A[i][j]=rr(p);if(!inv(A,R))continue;int ok=1;for(int i=0;i<3;i++){int a=0,b=0;for(int j=0;j<3;j++){a+=A[i][j]!=0;b+=R[i][j]!=0;}if(a<2||b<2)ok=0;}if(ok)return;}}
static int enc(int*u){return (u[0]*p+u[1])*p+u[2];} static void dec(int x,int*u){u[2]=x%p;x/=p;u[1]=x%p;u[0]=x/p;}
static int pw[3];
static int go(int o,int x){int q=part[o];int d=(x/pw[q])%p;return x+(T[o][d]-d)*pw[q];}
static int gob(int o,int x){int q=part[o];int d=(x/pw[q])%p;return x+(Tb[o][d]-d)*pw[q];}
static unsigned char *seen; static int *Q; static int *bk[4];
// best-first by a score 0..3, first come first served among equals. kind 0: memory only(all score 0) 1: V*(shown) 
static long scored;
static long best(int st,int goal,int V[3][3],int useview){ // V acts on hidden u: count rows with equal value
 memset(seen,0,NN);long n=0;scored=0;int hd[4]={0},tl[4]={0};int gu[3];dec(goal,gu);int tg[3];if(useview)for(int i=0;i<3;i++)tg[i]=(V[i][0]*gu[0]+V[i][1]*gu[1]+V[i][2]*gu[2])%p;
 bk[0][tl[0]++]=st;seen[st]=1;
 for(;;){int k=3;while(k>=0&&hd[k]==tl[k])k--;if(k<0)return -1;int x=bk[k][hd[k]++];
  for(int o=0;o<B;o++){int y=go(o,x);n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;int c=0;if(useview){int u[3];dec(y,u);for(int i=0;i<3;i++)c+=(V[i][0]*u[0]+V[i][1]*u[1]+V[i][2]*u[2])%p==tg[i];scored++;}bk[c][tl[c]++]=y;}}}}
static long randorder(int st,int goal){memset(seen,0,NN);long n=0;int m=0;Q[m++]=st;seen[st]=1;while(m){int i=rr(m);int x=Q[i];Q[i]=Q[--m];for(int o=0;o<B;o++){int y=go(o,x);n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;Q[m++]=y;}}}return -1;}
static long lastfirst(int st,int goal){memset(seen,0,NN);long n=0;int m=0;Q[m++]=st;seen[st]=1;while(m){int x=Q[--m];for(int o=0;o<B;o++){int y=go(o,x);n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;Q[m++]=y;}}}return -1;}
static long restarts(int st,int goal,int d){long n=0;for(;n<200000000L;){int x=st;for(int k=0;k<d;k++){x=go(rr(B),x);n++;if(x==goal)return n;}}return n;}
// two-ended with memory: always leaves the next place of the side with the shorter waiting line. back=1: facts may be read backwards
static long twoended(int st,int goal){memset(seen,0,NN);int*A=bk[0],*C=bk[1];int ha=0,ta=0,hc=0,tc=0;long n=0;A[ta++]=st;C[tc++]=goal;seen[st]=1;seen[goal]=2;
 for(;;){int f=(ta-ha)<=(tc-hc)&&ta>ha;if(f){int x=A[ha++];for(int o=0;o<B;o++){int y=go(o,x);n++;if(seen[y]==2)return n;if(!seen[y]){seen[y]=1;A[ta++]=y;}}}else{int x=C[hc++];for(int o=0;o<B;o++){int y=gob(o,x);n++;if(seen[y]==1)return n;if(!seen[y]){seen[y]=2;C[tc++]=y;}}}}}
// commuting groups, nothing known of sums: which operations can be exchanged (two places each), groups = those that cannot; then: all places group a reaches from the start, all places group c reaches from the goal backwards, group b in between
static long commute(int st,int goal,int*okp){long n=0;int adj[B][B];memset(adj,0,sizeof adj);for(int t=0;t<2;t++){int x=rr(NN);int f[B];for(int o=0;o<B;o++){f[o]=go(o,x);n++;}for(int a=0;a<B;a++)for(int b=a+1;b<B;b++){n+=2;if(go(b,f[a])!=go(a,f[b]))adj[a][b]=adj[b][a]=1;}}
 int g[B],k=0;for(int i=0;i<B;i++)g[i]=-1;for(int i=0;i<B;i++)if(g[i]<0){int stk[B],m=0;stk[m++]=i;g[i]=k;while(m){int a=stk[--m];for(int b=0;b<B;b++)if(adj[a][b]&&g[b]<0){g[b]=k;stk[m++]=b;}}k++;}
 *okp=0;if(k!=3)return -n;for(int a=0;a<B;a++)for(int b=0;b<B;b++)if((g[a]==g[b])!=(part[a]==part[b]))return -n;*okp=1;
 // orbit of the goal backwards under group 2
 memset(seen,0,NN);int m=0,h=0;Q[m++]=goal;seen[goal]=1;while(h<m){int x=Q[h++];for(int o=0;o<B;o++)if(g[o]==2){int y=gob(o,x);n++;if(!seen[y]){seen[y]=1;Q[m++]=y;}}}
 // places group 0 reaches from the start, in order of distance; from each go on with group 1, breadth first over the pair (so by total distance)
 int*A=bk[0];int*L=bk[1];int ha=0,ta=0;A[ta]=st;L[ta++]=0;if(seen[st]==1)return n;seen[st]=2;
 while(ha<ta){int x=A[ha],l=L[ha++];for(int o=0;o<B;o++)if(g[o]==1||(g[o]==0&&l==0)){int y=go(o,x);n++;if(seen[y]==1)return n;if(!seen[y]){seen[y]=2;A[ta]=y;L[ta++]=g[o]==1;}}}
 *okp=0;return -n;}
// the list of views: sums needed in full, and with giving up on a view as soon as it moves under more operations than the third best so far; same three views must come out
static void listfinder(int K,long*full,long*early,int*good,int*same){int D[B*8][3],own[B*8],m=0;for(int t=0;t<K;t++)for(int o=0;o<B;o++){int u=rr(p);int k=(T[o][u]-u+p)%p;for(int i=0;i<3;i++)D[m][i]=k*M[i][part[o]]%p;own[m++]=o;}
 long fu=0,ea=0;int bs[3]={99,99,99};int bw[3][3];int es[3]={99,99,99};int ew[3][3];memset(bw,0,sizeof bw);memset(ew,0,sizeof ew);
 for(int id=0;id<p*p+p+1;id++){int w[3];if(id<p*p){w[0]=1;w[1]=id/p;w[2]=id%p;}else if(id<p*p+p){w[0]=0;w[1]=1;w[2]=id-p*p;}else{w[0]=0;w[1]=0;w[2]=1;}
  int mv[B]={0},c=0,stop=0,e2=0;for(int i=0;i<m;i++){fu++;int z=(w[0]*D[i][0]+w[1]*D[i][1]+w[2]*D[i][2])%p;if(!stop){ea++;}if(z&&!mv[own[i]]){mv[own[i]]=1;c++;if(!stop&&c>es[2])stop=1;}}
  // equal counts: list order decides, as in the program (smaller view first)
  if(c<bs[2]){int k=2;while(k>0&&c<bs[k-1]){bs[k]=bs[k-1];memcpy(bw[k],bw[k-1],12);k--;}bs[k]=c;memcpy(bw[k],w,12);}
  if(!stop&&c<es[2]){int k=2;while(k>0&&c<es[k-1]){es[k]=es[k-1];memcpy(ew[k],ew[k-1],12);k--;}es[k]=c;memcpy(ew[k],w,12);}}
 *full=fu;*early=ea;*same=!memcmp(bw,ew,sizeof bw);int gd=1;for(int k=0;k<3;k++){int any=0;for(int q=0;q<3;q++){int par=1;for(int i=0;i<3;i++)for(int j=0;j<3;j++)if((bw[k][i]*Ni[q][j]-bw[k][j]*Ni[q][i])%p)par=0;any|=par;}gd&=any;}*good=gd;}
static long commuteF(int st,int goal,int*okp){long n=0;int adj[B][B];memset(adj,0,sizeof adj);for(int t=0;t<2;t++){int x=rr(NN);int f[B];for(int o=0;o<B;o++){f[o]=go(o,x);n++;}for(int a=0;a<B;a++)for(int b=a+1;b<B;b++){n+=2;if(go(b,f[a])!=go(a,f[b]))adj[a][b]=adj[b][a]=1;}}
 int g[B],k=0;for(int i=0;i<B;i++)g[i]=-1;for(int i=0;i<B;i++)if(g[i]<0){int stk[B],m=0;stk[m++]=i;g[i]=k;while(m){int a=stk[--m];for(int b=0;b<B;b++)if(adj[a][b]&&g[b]<0){g[b]=k;stk[m++]=b;}}k++;}
 *okp=k==3;if(k!=3)return -n;
 memset(seen,0,NN);int m=0,h=0;Q[m++]=goal;seen[goal]=1;while(h<m){int x=Q[h++];for(int o=0;o<B;o++)if(g[o]==2){int y=go(o,x);n++;if(!seen[y]){seen[y]=1;Q[m++]=y;}}}
 int*A=bk[0];int*L=bk[1];int ha=0,ta=0,meet=-1;A[ta]=st;L[ta++]=0;if(seen[st]==1)meet=st;seen[st]=seen[st]==1?1:2;
 while(meet<0&&ha<ta){int x=A[ha],l=L[ha++];for(int o=0;o<B&&meet<0;o++)if(g[o]==1||(g[o]==0&&l==0)){int y=go(o,x);n++;if(seen[y]==1){meet=y;break;}if(!seen[y]){seen[y]=2;A[ta]=y;L[ta++]=g[o]==1;}}}
 if(meet<0){*okp=0;return -n;}if(meet==goal)return n;
 memset(seen,0,NN);m=h=0;Q[m++]=meet;seen[meet]=1;while(h<m){int x=Q[h++];for(int o=0;o<B;o++)if(g[o]==2){int y=go(o,x);n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;Q[m++]=y;}}}*okp=0;return -n;}
static long byparts(int st,int goal){long n=0;int gu[3];dec(goal,gu);int x=st;for(int q=0;q<3;q++){int u[3];dec(x,u);if(u[q]==gu[q])continue;int tgt=x+(gu[q]-u[q])*pw[q];memset(seen,0,NN);int m=0,h=0,f=0;Q[m++]=x;seen[x]=1;while(!f){int y0=Q[h++];for(int o=0;o<B&&!f;o++)if(part[o]==q){int y=go(o,y0);n++;if(y==tgt)f=1;if(!seen[y]){seen[y]=1;Q[m++]=y;}}}x=tgt;}return n;}
int main(int c,char**v){p=atoi(v[1]);int E=atoi(v[2]);int EE[3]={E/100,E/10%10,E%10},W=atoi(v[3]);s0=strtoull(v[4],0,10)*1000003ULL+p*101+E;NN=p*p*p;pw[0]=p*p;pw[1]=p;pw[2]=1;seen=malloc(NN);Q=malloc(4L*NN);for(int i=0;i<4;i++)bk[i]=malloc(4L*NN);
 printf("world mem shown wrong view viewscored randorder lastfirst restarts twoended commute commok list_full list_early list_good list_same full1 early1 good1 commuteF okF byparts\n");
 for(int w=0;w<W;w++){lot(M,Ni);for(int o=0;o<B;o++)part[o]=o/H;for(int i=B-1;i>0;i--){int j=rr(i+1);int t=part[i];part[i]=part[j];part[j]=t;}
  for(int o=0;o<B;o++){for(int i=0;i<p;i++)T[o][i]=i;for(int i=p-1;i>0;i--){int j=rr(i+1);int t=T[o][i];T[o][i]=T[o][j];T[o][j]=t;}for(int i=0;i<p;i++)Tb[o][T[o][i]]=i;}
  int u[3],g[3],bad=0;for(int q=0;q<3;q++){u[q]=rr(p);int L[64];memset(L,-1,sizeof L);int qu[64],h=0,t=0;qu[t++]=u[q];L[u[q]]=0;while(h<t){int x=qu[h++];for(int o=0;o<B;o++)if(part[o]==q&&L[T[o][x]]<0){L[T[o][x]]=L[x]+1;qu[t++]=T[o][x];}}int cand[64],m=0;for(int i=0;i<p;i++)if(L[i]==EE[q])cand[m++]=i;if(!m){bad=1;break;}g[q]=cand[rr(m)];}
  if(bad){w--;continue;}
  int st=enc(u),goal=enc(g);int I3[3][3]={{1,0,0},{0,1,0},{0,0,1}},X[3][3],Xi[3][3],WM[3][3];lot(X,Xi);for(int i=0;i<3;i++)for(int j=0;j<3;j++)WM[i][j]=(X[i][0]*M[0][j]+X[i][1]*M[1][j]+X[i][2]*M[2][j])%p;
  long a=best(st,goal,I3,0),b=best(st,goal,M,1),d=best(st,goal,WM,1),e=best(st,goal,I3,1),sc=scored;long r1=randorder(st,goal),r2=lastfirst(st,goal),r3=-1L,t2=twoended(st,goal);int ok;long cm=commute(st,goal,&ok);
  long fu,ea,f1,e1;int gd,sm,g1,s1;listfinder(3,&fu,&ea,&gd,&sm);listfinder(1,&f1,&e1,&g1,&s1);int okF;long cf=commuteF(st,goal,&okF);long bp=byparts(st,goal);
  printf("%d %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %d %ld %ld %d %d %ld %ld %d %ld %d %ld\n",w,a,b,d,e,sc,r1,r2,r3,t2,cm,ok,fu,ea,gd,sm,f1,e1,g1,cf,okF,bp);}
}
