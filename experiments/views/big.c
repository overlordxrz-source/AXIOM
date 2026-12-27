// VIEWS1, the step law in large worlds: nothing is stored but the places visited; what an operation does at a place is computed from a hash.
// g parts, h operations a part, s symbols, exceptions at a share e. Ways: best-first by parts right (hidden view given), both ends (backward facts free of thinking). One line a world.
// usage: big G H S E WORLDS SEED CAP(places)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; static u64 s0,ws; static u64 mix(u64 z){z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);} static u64 rn(){return mix(s0+=0x9E3779B97F4A7C15ULL);}
static int rr(int n){return (int)(rn()%(u64)n);} static int g,h,s,b,T[64][256],I[64][256]; static double e; static u64 pw[8];
static u64 F(int o,u64 x){int q=o/h,a=x/pw[q]%s;u64 y=x+((u64)T[o][a]-(u64)a)*pw[q],k=mix(ws+mix(x*64+o+1));if((k>>11)*(1.0/9007199254740992.0)<e){u64 k2=mix(k+0x9E3779B97F4A7C15ULL);int z=(q+1+(int)(k2%(g-1)))%g,u=x/pw[z]%s,n=(u+1+(int)((k2>>20)%(s-1)))%s;y+=((u64)n-(u64)u)*pw[z];}return y;}
#define HB 26
static u64*K;static unsigned char*M;static u64 used; // hash set of place+1 with a mark
static u64 slot(u64 x){u64 i=mix(x+77)>>(64-HB);while(K[i]&&K[i]!=x+1)i=(i+1)&((1ULL<<HB)-1);return i;}
static void clear(){memset(K,0,8ULL<<HB);memset(M,0,1ULL<<HB);used=0;} static int mark(u64 x){u64 i=slot(x);return K[i]?M[i]:0;} static void put(u64 x,int m){u64 i=slot(x);if(!K[i])used++;K[i]=x+1;M[i]=m;}
int main(int c,char**v){g=atoi(v[1]);h=atoi(v[2]);s=atoi(v[3]);e=atof(v[4]);int W=atoi(v[5]);s0=strtoull(v[6],0,10)*7919+g*1000003+h*10007+s*101+(u64)(e*1000);u64 cap=strtoull(v[7],0,10);b=g*h;u64 lim=(u64)(e*9007199254740992.0);if((double)lim<e*9007199254740992.0)lim++;pw[0]=1;for(int i=1;i<8;i++)pw[i]=pw[i-1]*s;
 K=malloc(8ULL<<HB);M=malloc(1ULL<<HB);u64*bk[9];u64 H[9],L[9],C[9];for(int i=0;i<=g;i++){C[i]=1024;bk[i]=malloc(8*C[i]);}u64*A=malloc(8*(cap+1024)),*Z=malloc(8*(cap+1024));
 for(int w=0;w<W;w++){ws=rn();for(int o=0;o<b;o++){for(int i=0;i<s;i++)T[o][i]=i;for(int i=s-1;i>0;i--){int j=rr(i+1),x=T[o][i];T[o][i]=T[o][j];T[o][j]=x;}for(int i=0;i<s;i++)I[o][T[o][i]]=i;}
  u64 st=0,goal;for(int i=0;i<g;i++)st+=rr(s)*pw[i];goal=st;for(int i=0;i<2000;i++)goal=F(rr(b),goal);if(goal==st){w--;continue;}
  long vw=0,two=0;int right=0,ok=0;for(int i=0;i<=g;i++)H[i]=L[i]=0;clear();put(st,1);bk[0][L[0]++]=st;
  while(used<cap){int k=g;while(k>=0&&H[k]==L[k])k--;if(k<0)break;u64 x=bk[k][H[k]++];for(int o=0;o<b;o++){u64 y=F(o,x);vw++;if(y==goal){ok=1;goto m2;}if(!mark(y)){put(y,1);int r=0;for(int i=0;i<g;i++)r+=y/pw[i]%s==goal/pw[i]%s;if(L[r]==C[r]){C[r]*=2;bk[r]=realloc(bk[r],8*C[r]);}bk[r][L[r]++]=y;}}}m2:right=ok;
  ok=0;clear();u64 ha=0,ta=0,hc=0,tc=0;A[ta++]=st;Z[tc++]=goal;put(st,1);put(goal,2);
  while(used<cap){u64 fa=ta-ha,fc=tc-hc;if(!fa&&!fc)break;if(fa&&(!fc||fa<=fc)){u64 x=A[ha++];for(int o=0;o<b;o++){u64 y=F(o,x);two++;int m=mark(y);if(m==2){ok=1;goto m3;}if(!m){put(y,1);A[ta++]=y;}}}
   else{u64 y=Z[hc++];for(int o=0;o<b;o++){two++;int q=o/h,a=y/pw[q]%s;u64 x0=y+((u64)I[o][a]-(u64)a)*pw[q];for(int z=0;z<g;z++){int cu=x0/pw[z]%s;if(z==q){if(F(o,x0)!=y)continue;}
     for(int u=0;u<(z==q?1:s);u++){if(z!=q&&u==cu)continue;u64 x=z==q?x0:x0+((u64)u-(u64)cu)*pw[z];
      if(z!=q){u64 k=mix(ws+mix(x*64+o+1));if((k>>11)>=lim)continue;u64 k2=mix(k+0x9E3779B97F4A7C15ULL);if((q+1+(int)(k2%(g-1)))%g!=z||(u+1+(int)((k2>>20)%(s-1)))%s!=cu)continue;}
      int m=mark(x);if(m==1){ok=1;goto m3;}if(!m){put(x,2);Z[tc++]=x;}}}}}}m3:;
  printf("%d %d %d %g %d view %ld %d two %ld %d\n",g,h,s,e,w,vw,right,two,ok);fflush(stdout);}
 return 0;}
