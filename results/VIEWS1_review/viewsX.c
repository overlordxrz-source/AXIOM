// VIEWS1: useful views with exceptions. 3 hidden parts of p symbols, 12 operations (4 a part) as full tables over all places. Shown symbols = M * hidden mod p.
// A look = what one operation does at one place. usage: views P WORLDS SEED KIND PARAM ; prints one line a (world, view) and one a world.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define G 3
#ifndef HH
#define HH 4
#endif
#define B (3*HH)
typedef uint64_t u64; static u64 s0; static u64 rn(){u64 z=(s0+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static int rr(int n){return (int)(rn()%(u64)n);} static double rd(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int p,NN,pw[3]; static int *F[B],*pre[B],*nxt[B]; static int part[B]; static int iv[128];
typedef int Mat[3][3];
static int enc(const int*u){return (u[0]*p+u[1])*p+u[2];} static void dec(int x,int*u){u[2]=x%p;x/=p;u[1]=x%p;u[0]=x/p;}
static int inv(Mat A,Mat R){int a[3][6];for(int i=0;i<3;i++)for(int j=0;j<3;j++){a[i][j]=A[i][j]%p;a[i][3+j]=i==j;}
 for(int c=0;c<3;c++){int k=-1;for(int i=c;i<3;i++)if(a[i][c]){k=i;break;}if(k<0)return 0;for(int j=0;j<6;j++){int t=a[c][j];a[c][j]=a[k][j];a[k][j]=t;}
  int q=iv[a[c][c]];for(int j=0;j<6;j++)a[c][j]=a[c][j]*q%p;for(int i=0;i<3;i++)if(i!=c){int f=a[i][c];for(int j=0;j<6;j++)a[i][j]=((a[i][j]-f*a[c][j])%p+p)%p;}}
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)R[i][j]=a[i][3+j];return 1;}
static void mul(Mat A,Mat C,Mat R){for(int i=0;i<3;i++)for(int j=0;j<3;j++){int s=0;for(int k=0;k<3;k++)s+=A[i][k]*C[k][j];R[i][j]=s%p;}}
static void lot(Mat A){Mat R;for(;;){for(int i=0;i<3;i++)for(int j=0;j<3;j++)A[i][j]=rr(p);if(!inv(A,R))continue;int ok=1;for(int i=0;i<3;i++){int a=0,b=0;for(int j=0;j<3;j++){a+=A[i][j]!=0;b+=R[i][j]!=0;}if(a<2||b<2)ok=0;}if(ok)return;}}
static void perm(int*t){for(int i=0;i<p;i++)t[i]=i;for(int i=p-1;i>0;i--){int j=rr(i+1);int x=t[i];t[i]=t[j];t[j]=x;}}
static void world(const char*k,double e){int t[128],t2[128];
 for(int o=0;o<B;o++)part[o]=o/HH;for(int i=B-1;i>0;i--){int j=rr(i+1);int x=part[i];part[i]=part[j];part[j]=x;}
 for(int o=0;o<B;o++){int q=part[o],s=(q+1+rr(2))%3;perm(t);perm(t2);int*L=NULL;if(!strcmp(k,"amount")){L=malloc(sizeof(int)*p*p*p);for(int a=0;a<p*p;a++)perm(L+a*p);}
  int bad=!strcmp(k,"ops")&&o<(int)e; if(!strcmp(k,"alltwo"))bad=1; char open[128];int no=(int)(e*p+.5);if(no<1)no=1;if(!strcmp(k,"lock")){int z[128];perm(z);for(int i=0;i<p;i++)open[z[i]]=i<no;s=(q+1)%3;}
  for(int x=0;x<NN;x++){int u[3];dec(x,u);int v[3]={u[0],u[1],u[2]};v[q]=t[u[q]];if(bad)v[s]=t2[u[s]];
   if(!strcmp(k,"places")&&rd()<e){int z=(q+1+rr(2))%3;v[z]=(u[z]+1+rr(p-1))%p;}
   if(L)v[q]=L[(u[(q+1)%3]*p+u[(q+2)%3])*p+u[q]];
   if(!strcmp(k,"lock")&&!open[u[s]])v[q]=u[q];
   F[o][x]=enc(v);}
  free(L);
  for(int x=0;x<NN;x++)pre[o][x]=-1;for(int x=NN-1;x>=0;x--){nxt[o][x]=pre[o][F[o][x]];pre[o][F[o][x]]=x;}}}
static unsigned char*seen;static int*bk[4],*dist,*par,*Lv;static unsigned char*seen2;
static long memsearch(int st,int goal,long cap){memset(seen,0,NN);int*Q=bk[0];int h=0,t=0;long n=0;Q[t++]=st;seen[st]=1;while(h<t){int x=Q[h++];for(int o=0;o<B;o++){int y=F[o][x];n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;Q[t++]=y;}}if(n>cap)return cap;}return -1;}
static int score(Mat V,const int*tg,int y){int u[3],c=0;dec(y,u);for(int i=0;i<3;i++)c+=(V[i][0]*u[0]+V[i][1]*u[1]+V[i][2]*u[2])%p==tg[i];return c;}
static void target(Mat V,int goal,int*tg){int u[3];dec(goal,u);for(int i=0;i<3;i++)tg[i]=(V[i][0]*u[0]+V[i][1]*u[1]+V[i][2]*u[2])%p;}
static long NS;
static long viewsearch(Mat V,int st,int goal,long cap){memset(seen,0,NN);long n=0;int hd[4]={0},tl[4]={0},tg[3];target(V,goal,tg);bk[0][tl[0]++]=st;seen[st]=1;
 for(;;){int k=3;while(k>=0&&hd[k]==tl[k])k--;if(k<0)return -1;int x=bk[k][hd[k]++];for(int o=0;o<B;o++){int y=F[o][x];n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;NS++;int c=score(V,tg,y);bk[c][tl[c]++]=y;}}if(n>cap)return cap;}}
static long twoended(int st,int goal){memset(seen,0,NN);int*A=bk[0],*C=bk[1];int ha=0,ta=0,hc=0,tc=0;long n=0;A[ta++]=st;C[tc++]=goal;seen[st]=1;seen[goal]=2;
 for(;;){int fa=ta-ha,fc=tc-hc;if(!fa&&!fc)return -1;int f=fa&&(!fc||fa<=fc);if(f){int x=A[ha++];for(int o=0;o<B;o++){int y=F[o][x];n++;if(seen[y]==2)return n;if(!seen[y]){seen[y]=1;A[ta++]=y;}}}
  else{int x=C[hc++];for(int o=0;o<B;o++){n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(seen[y]==1)return n;if(!seen[y]){seen[y]=2;C[tc++]=y;}}}}}}
static long lotends(int st,int goal){u64 keep=s0;s0^=0xABCDEF12345ULL;memset(seen,0,NN);int*A=bk[0],*C=bk[1];int na=0,nc=0;long n=0;A[na++]=st;C[nc++]=goal;seen[st]=1;seen[goal]=2;
 for(;;){if(!na&&!nc){n=-1;break;}if(na&&(!nc||na<=nc)){int i=rr(na),x=A[i];A[i]=A[--na];for(int o=0;o<B;o++){int y=F[o][x];n++;if(seen[y]==2)goto z;if(!seen[y]){seen[y]=1;A[na++]=y;}}}
  else{int i=rr(nc),x=C[i];C[i]=C[--nc];for(int o=0;o<B;o++){n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(seen[y]==1)goto z;if(!seen[y]){seen[y]=2;C[nc++]=y;}}}}}
 z:s0=keep;return n;}
// exchangeability; told generously (at no cost) as soon as its groups equal the true ones; then group 0 before group 1 forwards, group 2 backwards; if that dies out, both ends without groups
static long commute(int st,int goal,int*how){long n=0;int c[B][B];memset(c,0,sizeof c);int t=0;*how=0;
 for(int T=2;T<=16;T*=2){for(;t<T;t++){int x=rr(NN),f[B];for(int o=0;o<B;o++)f[o]=F[o][x];n+=B;for(int a=0;a<B;a++)for(int b=a+1;b<B;b++){n+=2;if(F[b][f[a]]==F[a][f[b]]){c[a][b]++;}}}
  double lo=1,hi=0;for(int a=0;a<B;a++)for(int b=a+1;b<B;b++){double s=(double)c[a][b]/T;if(part[a]==part[b]){if(s>hi)hi=s;}else if(s<lo)lo=s;}if(lo>hi){*how=T;break;}}
 if(!*how)return n+twoended(st,goal);
 memset(seen2,0,3L*NN);int*A=bk[0],*C=bk[1];int ha=0,ta=0,hc=0,tc=0;A[ta++]=st;seen2[st]=1;C[tc++]=goal;seen2[2*NN+goal]=1;if(st==goal)return n;
 for(;;){int fa=ta-ha,fc=tc-hc;if(!fa&&!fc)break;int f=fa&&(!fc||fa<=fc);
  if(f){int z=A[ha++],sg=z/NN,x=z%NN;for(int o=0;o<B;o++)if(part[o]<2&&part[o]>=sg){int y=F[o][x],k=part[o]*NN+y;n++;if(seen2[2*NN+y])return n;if(!seen2[k]){seen2[k]=1;if(ta<2*NN)A[ta++]=k;}}}
  else{int x=C[hc++];for(int o=0;o<B;o++)if(part[o]==2){n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(seen2[y]||seen2[NN+y])return n;if(!seen2[2*NN+y]){seen2[2*NN+y]=1;C[tc++]=y;}}}}}
 *how=-*how;return n+twoended(st,goal);}
static int norm(int*d){for(int i=0;i<3;i++)if(d[i]){int q=iv[d[i]];for(int j=0;j<3;j++)d[j]=d[j]*q%p;return 1;}return 0;}
static int key(int*d){return enc(d);}
static int cmpi(const void*a,const void*b){int x=*(int*)a,y=*(int*)b;return x<y?-1:x>y;}
typedef struct{int c,k;}CK;static int cmpc(const void*a,const void*b){const CK*x=a,*y=b;return x->c!=y->c?y->c-x->c:x->k-y->k;}
static int isview(Mat H){for(int i=0;i<3;i++){int z=0;for(int j=0;j<3;j++)z+=H[i][j]!=0;if(z!=1)return 0;}for(int j=0;j<3;j++){int z=0;for(int i=0;i<3;i++)z+=H[i][j]!=0;if(z!=1)return 0;}return 1;}
static int det0(Mat A){Mat R;return !inv(A,R);}
// top three independent keys by votes; ok if the third chosen beats the best left out by 2 votes. dual=0: directions of changes; dual=1: lines that pairs of changes leave alone
static int pick(int*ks,int m,Mat out,double*sums){qsort(ks,m,sizeof(int),cmpi);static CK*ck=NULL;static int cap=0;if(m>cap){cap=m+100;ck=realloc(ck,cap*sizeof(CK));}int q=0;for(int i=0;i<m;){int j=i;while(j<m&&ks[j]==ks[i])j++;ck[q].c=j-i;ck[q++].k=ks[i];i=j;}qsort(ck,q,sizeof(CK),cmpc);
 int got=0,last=0,left=0;for(int i=0;i<q&&(got<3||!left);i++){int d[3];dec(ck[i].k,d);if(got<3){for(int j=0;j<3;j++)out[got][j]=d[j];int ok=1;if(got==1)ok=ck[i].k!=enc(out[0]);if(got==2){ok=!det0(out);}if(ok){got++;last=ck[i].c;}else if(got<3&&ck[i].c>left&&0)left=ck[i].c;}else{left=ck[i].c;}}
 *sums+=0;return got==3&&last>=2&&last>=left+2;}
static Mat Msh; static int nprobe; static int (*D)[3];
static int finder(int dual,Mat H,long*looks,double*sums){*looks=0;*sums=0;int n=0;static int*ks=NULL;if(!ks)ks=malloc(sizeof(int)*800*800);
 for(int K=3;K<=48;K*=2){for(;n<K*B;n++){int o=n%B,x=rr(NN),u[3],v[3];dec(x,u);dec(F[o][x],v);for(int i=0;i<3;i++){int s=0;for(int j=0;j<3;j++)s+=Msh[i][j]*((v[j]-u[j]+p)%p);D[n][i]=s%p;}++*looks;norm(D[n]);*sums+=3;}
  int m=0;Mat W,R;
  if(!dual){for(int i=0;i<n;i++)if(D[i][0]||D[i][1]||D[i][2])ks[m++]=key(D[i]);if(pick(ks,m,R,sums)){Mat T;for(int i=0;i<3;i++)for(int j=0;j<3;j++)T[i][j]=R[j][i];inv(T,W);*sums+=51;mul(W,Msh,H);return K;}}
  else{int nn=n<150?n:150;for(int i=0;i<nn;i++)for(int j=i+1;j<nn;j++){int*a=D[i],*b=D[j];int c[3]={((a[1]*b[2]-a[2]*b[1])%p+p)%p,((a[2]*b[0]-a[0]*b[2])%p+p)%p,((a[0]*b[1]-a[1]*b[0])%p+p)%p};*sums+=9;if(norm(c))ks[m++]=key(c);}
   if(pick(ks,m,W,sums)){mul(W,Msh,H);return K;}if(n>=150)return 0;}}
 return 0;}
static double still(Mat V,int n){double s=0;for(int i=0;i<n;i++){int o=i%B,x=rr(NN),y=F[o][x],tg[3];target(V,x,tg);s+=score(V,tg,y)/3.0;if(y==x)s-=1;}return s/n;}
static double practice(Mat V,int*S,int*Go,int k,long*looks){double s=0;for(int i=0;i<k;i++){long c=viewsearch(V,S[i],Go[i],2000);if(c<0)c=2000;*looks+=c;s+=log10((double)c);}return s/k;}
int main(int ac,char**av){p=atoi(av[1]);int W=atoi(av[2]);s0=strtoull(av[3],0,10)*1000003ULL+p;const char*k=av[4];double e=atof(av[5]);for(const char*z=av[4];*z;z++)s0=s0*131+*z;s0+=(u64)(e*1000);
 NN=p*p*p;for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(a*b%p==1)iv[a]=b;for(int o=0;o<B;o++){F[o]=malloc(4L*NN);pre[o]=malloc(4L*NN);nxt[o]=malloc(4L*NN);}for(int i=0;i<4;i++)bk[i]=malloc(8L*NN);seen=malloc(NN);seen2=malloc(3L*NN);dist=malloc(4L*NN);par=malloc(4L*NN);D=malloc(sizeof(int)*3*800);
 for(int w=0;w<W;w++){world(k,e);lot(Msh);int st,goal,t;for(;;){st=rr(NN);for(int i=0;i<NN;i++)dist[i]=-1;int*Q=bk[0];int h=0;t=0;Q[t++]=st;dist[st]=0;par[st]=-1;while(h<t){int x=Q[h++];for(int o=0;o<B;o++){int y=F[o][x];if(dist[y]<0){dist[y]=dist[x]+1;par[y]=x;Q[t++]=y;}}}if(t>1){goal=Q[1+rr(t-1)];break;}}
  int depth=dist[goal],how;long mem=memsearch(st,goal,1L<<40),two=twoended(st,goal),lt=lotends(st,goal),com=commute(st,goal,&how);
  Mat H1,H2;long l1,l2;double q1,q2;int k1=finder(0,H1,&l1,&q1),k2=finder(1,H2,&l2,&q2);int g1=k1&&isview(H1),g2=k2&&isview(H2);
  printf("W %s %g %d %d reach %d depth %d mem %ld two %ld com %ld how %d vote %d %d %ld %.0f pair %d %d %ld %.0f\n",k,e,p,w,t,depth,mem,two,com,how,k1?1:0,g1,l1,q1,k2?1:0,g2,l2,q2);
  int S[5],Go[5];for(int i=0;i<5;i++){do{S[i]=rr(NN);int x=S[i];for(int j=0;j<4;j++)x=F[rr(B)][x];Go[i]=x;}while(Go[i]==S[i]&&rr(50));}
  static int path[100000];int m=0;for(int x=goal;x>=0&&m<100000;x=par[x])path[m++]=x; // path[0]=goal .. path[m-1]=start
  const char*nm[]={"hidden","shown","wrong","twothirds","voted","paired"};
  for(int v=0;v<6;v++){Mat V;memset(V,0,sizeof V);if(v==0||v==3)for(int i=0;i<3;i++)V[i][i]=1;if(v==1)memcpy(V,Msh,sizeof V);if(v==2)lot(V);if(v==3){Mat R;int i=rr(3);do{for(int j=0;j<3;j++)V[i][j]=rr(p);}while(!V[i][i]||!V[i][(i+1)%3]||!V[i][(i+2)%3]||!inv(V,R));}if(v==4){if(!k1)continue;memcpy(V,H1,sizeof V);}if(v==5){if(!k2)continue;memcpy(V,H2,sizeof V);}
   NS=0;long c=viewsearch(V,st,goal,1L<<40),pl=0;if(v==0)printf("X lot %ld\n",lt);if(v==4)printf("X voted looks %ld scored %ld finder %ld %.0f\n",c,NS,l1,q1);double pr=practice(V,S,Go,5,&pl),sl=still(V,36);int tg[3];target(V,goal,tg);double a=0;long np=0;int near=0;for(int i=1;i<m&&m<3000;i++)for(int j=i+1;j<m;j++){int x=score(V,tg,path[i]),y=score(V,tg,path[j]);a+=x>y?1:x==y?.5:0;np++;}if(m>1)near=score(V,tg,path[1]);
   printf("V %s %g %d %d %s cost %ld practice %.3f plooks %ld still %.3f progress %.3f near %d right %d\n",k,e,p,w,nm[v],c,pr,pl,sl,np?a/np:.5,near,isview(V));}
  fflush(stdout);}
 return 0;}
