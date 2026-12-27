// reviewer: big.c's worlds (same step rule); more ways and two ways of drawing the goal; optional fixed second part for each operation
// usage: bigR G H S E WORLDS SEED CAP GOAL(0 walk,1 lot) FIXED(0,1)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64; static u64 s0,ws; static u64 mix(u64 z){z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);} static u64 rn(){return mix(s0+=0x9E3779B97F4A7C15ULL);}
static u64 rl(u64 n){return rn()%n;} static int rr(int n){return (int)rl(n);} static int g,h,s,b,fixd,T[64][2048],I[64][2048],Z2[64]; static double e; static u64 pw[9];
static int thrown(int o,int q,u64 k2){return fixd?Z2[o]:(q+1+(int)(k2%(g-1)))%g;}
static u64 F(int o,u64 x){int q=o/h,a=x/pw[q]%s;u64 y=x+((u64)T[o][a]-(u64)a)*pw[q],k=mix(ws+mix(x*64+o+1));if((k>>11)*(1.0/9007199254740992.0)<e){u64 k2=mix(k+0x9E3779B97F4A7C15ULL);int z=thrown(o,q,k2),u=x/pw[z]%s,n=(u+1+(int)((k2>>20)%(s-1)))%s;y+=((u64)n-(u64)u)*pw[z];}return y;}
static int HB=25; static u64*K;static unsigned char*M;static u64 used,cap;
static u64 slot(u64 x){u64 i=mix(x+77)>>(64-HB);while(K[i]&&K[i]!=x+1)i=(i+1)&((1ULL<<HB)-1);return i;}
static void clear(){memset(K,0,8ULL<<HB);memset(M,0,1ULL<<HB);used=0;} static int mark(u64 x){u64 i=slot(x);return K[i]?M[i]:0;} static void put(u64 x,int m){u64 i=slot(x);if(!K[i])used++;K[i]=x+1;M[i]=m;}
typedef struct{u64*a;u64 h,t,c;}Q; static void push(Q*q,u64 x){if(q->t==q->c){q->c=q->c?2*q->c:1024;q->a=realloc(q->a,8*q->c);}q->a[q->t++]=x;}
static int right(u64 y,u64 goal){int r=0;for(int i=0;i<g;i++)r+=y/pw[i]%s==goal/pw[i]%s;return r;}
static int preds(int o,u64 y,u64*out){int q=o/h,a=y/pw[q]%s,n=0;u64 x0=y+((u64)I[o][a]-(u64)a)*pw[q];if(F(o,x0)==y)out[n++]=x0;if(e<=0)return n;for(int z=0;z<g;z++)if(z!=q&&(!fixd||z==Z2[o])){int cu=x0/pw[z]%s;for(int u=0;u<s;u++)if(u!=cu){u64 x=x0+((u64)u-(u64)cu)*pw[z];if(F(o,x)==y)out[n++]=x;}}return n;}
static Q A[10],C[10];
// forward/backward order: 0 oldest first, 1 by parts equal to the goal, 2 by lot; oneway: no backward side
static long search(u64 st,u64 goal,int fo,int bo,int oneway,int alt,int*ok){for(int i=0;i<10;i++)A[i].h=A[i].t=C[i].h=C[i].t=0;clear();*ok=0;long n=0;long of=1,oc=1;push(&A[0],st);push(&C[0],goal);put(st,1);if(!oneway)put(goal,2);static u64 P[20000];int turn=0;
 while(used<cap){if(!of&&(oneway||!oc))return n;int f=oneway||(alt?(of&&(!oc||turn)):(of&&(!oc||of<=oc)));turn=!turn;Q*q=f?A:C;int od=f?fo:bo,k=od==1?g:0;while(q[k].h==q[k].t)k--;u64 x;if(od==2){u64 i=q[0].h+rl(q[0].t-q[0].h);x=q[0].a[i];q[0].a[i]=q[0].a[--q[0].t];}else x=q[k].a[q[k].h++];if(f)of--;else oc--;
  for(int o=0;o<b;o++){n++;if(f){u64 y=F(o,x);if(oneway&&y==goal){*ok=1;return n;}int m=mark(y);if(m==2){*ok=1;return n;}if(!m){put(y,1);push(&A[fo==1?right(y,goal):0],y);of++;}}
   else{int c=preds(o,x,P);for(int i=0;i<c;i++){int m=mark(P[i]);if(m==1){*ok=1;return n;}if(!m){put(P[i],2);push(&C[bo==1?right(P[i],goal):0],P[i]);oc++;}}}}}
 return n;}
static int cmp(const void*a,const void*b){long x=*(long*)a,y=*(long*)b;return x<y?-1:x>y;}
int main(int c,char**v){g=atoi(v[1]);h=atoi(v[2]);s=atoi(v[3]);e=atof(v[4]);int W=atoi(v[5]);s0=strtoull(v[6],0,10)*7919+g*1000003+h*10007+s*101+(u64)(e*1000);cap=strtoull(v[7],0,10);int gl=atoi(v[8]);fixd=atoi(v[9]);int skip=c>10;HB=2;while((1ULL<<HB)<cap*2)HB++;b=g*h;pw[0]=1;for(int i=1;i<9;i++)pw[i]=pw[i-1]*s;K=malloc(8ULL<<HB);M=malloc(1ULL<<HB);
 static long R[5][2000];int cut[5]={0};long skipped=0;
 for(int w=0;w<W;w++){ws=rn();for(int o=0;o<b;o++){Z2[o]=(o/h+1+rr(g-1))%g;for(int i=0;i<s;i++)T[o][i]=i;for(int i=s-1;i>0;i--){int j=rr(i+1),x=T[o][i];T[o][i]=T[o][j];T[o][j]=x;}for(int i=0;i<s;i++)I[o][T[o][i]]=i;}
  u64 st,goal;int ok;long n;
  for(;;){st=rl(pw[g]);if(gl)goal=rl(pw[g]);else{goal=st;for(int i=0;i<2000;i++)goal=F(rr(b),goal);}if(goal==st)continue;if(!gl&&skip){n=0;ok=0;break;}n=search(st,goal,2,2,0,0,&ok);if(ok||(!gl&&used>=cap))break;skipped++;if(skipped>200000){printf("no reachable goals\n");return 1;}} // goal by lot: drawn anew until reachable
  R[3][w]=n;cut[3]+=!ok;
  R[0][w]=search(st,goal,1,0,1,0,&ok);cut[0]+=!ok;
  if(!skip){R[1][w]=search(st,goal,0,0,0,0,&ok);cut[1]+=!ok;}else R[1][w]=0;
  R[2][w]=search(st,goal,1,1,0,1,&ok);cut[2]+=!ok;
  }
 printf("g%d h%d s%d e%g goal %s fixed %d W%d",g,h,s,e,gl?"lot":"walk",fixd,W);const char*nm[]={"view","both ends","VIEW FROM BOTH","both ends by lot"};
 for(int i=0;i<4;i++){double m=0;for(int w=0;w<W;w++)m+=log10(R[i][w]>0?R[i][w]:1);qsort(R[i],W,8,cmp);printf(" | %s med %ld gm %.0f cut %d",nm[i],(R[i][W/2]+R[i][(W-1)/2])/2,pow(10,m/W),cut[i]);}printf(" | goals redrawn %ld\n",skipped);return 0;}
