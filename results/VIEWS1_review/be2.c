// VIEWS2: from what size of world on does finding and using a view pay, with all sums charged and the rival made strong?
// 3 parts of s symbols, 4 operations a part; nothing stored but the places visited; exceptions from a hash. Written anew, not from views.c or big.c.
// usage: breakeven KIND S PARAM WORLDS SEED   KIND ops: PARAM operations always rearrange a second part too; places: share PARAM of all (operation, place) pairs throws a second part
// one line a world: looks of each way, places turned into the view (scored) by the two view ways, all found?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t U; enum{G=3,H=4,B=12,MX=1024}; static U seed; static U next(){U z=(seed+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static U mixh(U z){z=(z^(z>>33))*0xff51afd7ed558ccdULL;z=(z^(z>>33))*0xc4ceb9fe1a85ec53ULL;return z^(z>>33);}
static int S,isops,nbad; static double E; static U ws; static int T[B][MX],IT[B][MX],T2[B][MX],IT2[B][MX],sec[B];
static void perm(int*t,int*it){for(int i=0;i<S;i++)t[i]=i;for(int i=S-1;i>0;i--){int j=next()%(i+1),x=t[i];t[i]=t[j];t[j]=x;}for(int i=0;i<S;i++)it[t[i]]=i;}
typedef struct{int a[3];}P; static U code(P x){return((U)x.a[0]*S+x.a[1])*S+x.a[2];} static P dec(U c){P x;x.a[2]=c%S;c/=S;x.a[1]=c%S;x.a[0]=c/S;return x;}
static int exc(int o,U c,int*z,int*add){U k=mixh(ws+mixh(c*64+o+7));if((k>>11)*0x1p-53>=E)return 0;k=mixh(k+12345);*z=(o/H+1+(int)(k%2))%3;*add=1+(int)((k>>8)%(U)(S-1));return 1;}
static P step(int o,P x){int q=o/H,z,ad;P y=x;y.a[q]=T[o][x.a[q]];if(isops){if(o%H==0&&o/H<nbad)y.a[sec[o]]=T2[o][x.a[sec[o]]];}else if(exc(o,code(x),&z,&ad))y.a[z]=(x.a[z]+ad)%S;return y;}
static int before(int o,P y,P*out){int q=o/H,n=0,z,ad;P x=y;x.a[q]=IT[o][y.a[q]];if(isops){if(o%H==0&&o/H<nbad)x.a[sec[o]]=IT2[o][y.a[sec[o]]];out[0]=x;return 1;}
 if(!exc(o,code(x),&z,&ad))out[n++]=x;if(E>0)for(int w=1;w<3;w++){int p=(q+w)%3;P v=x;for(int u=0;u<S;u++){if(u==y.a[p])continue;v.a[p]=u;if(exc(o,code(v),&z,&ad)&&z==p&&(u+ad)%S==y.a[p])out[n++]=v;}}return n;}
// visited set
static U*key;static unsigned char*val;static U cap=1<<16,used;
static void wipe(){memset(val,0,cap);used=0;}
static unsigned char*slot(U k){U i=mixh(k+1)&(cap-1);while(val[i]&&key[i]!=k)i=(i+1)&(cap-1);key[i]=val[i]?key[i]:k;return val+i;}
static void grow(){U oc=cap,*ok=key;unsigned char*ov=val;cap*=2;key=malloc(8*cap);val=calloc(cap,1);for(U i=0;i<oc;i++)if(ov[i])*slot(ok[i])=ov[i];free(ok);free(ov);}
static void put(U k,int m){if(used*2>cap)grow();*slot(k)=m;used++;}
typedef struct{U*a;long h,t,c;}Q;static void push(Q*q,U x){if(q->t==q->c){q->c=q->c?2*q->c:1024;q->a=realloc(q->a,8*q->c);}q->a[q->t++]=x;}
static U take(Q*q,int lot){if(!lot)return q->a[q->h++];long i=q->h+(long)(next()%(U)(q->t-q->h));U x=q->a[i];q->a[i]=q->a[--q->t];return x;}
static Q D[2][4];static long scored;static P goal;
static int cls(P y,int view){if(!view)return 0;scored++;return(y.a[0]==goal.a[0])+(y.a[1]==goal.a[1])+(y.a[2]==goal.a[2]);}
// view: classes by parts right; lot: next place by lot (else oldest); both: also backwards from the goal, the two sides in turn
static long go(P st,int view,int lot,int both,int*ok){static P out[4*MX];for(int d=0;d<2;d++)for(int i=0;i<4;i++)D[d][i].h=D[d][i].t=0;wipe();scored=0;long n=0,open[2]={1,1};int turn=0;push(&D[0][cls(st,view)],code(st));put(code(st),1);push(&D[1][view?3:0],code(goal));if(both)put(code(goal),2);*ok=0;
 for(;;){int d=both?turn:0;turn=!turn;if(!open[d]){if(!both)return n;d=!d;if(!open[d])return n;}int k=3;while(D[d][k].h==D[d][k].t)k--;P x=dec(take(&D[d][k],lot));open[d]--;
  for(int o=0;o<B;o++){n++;int c=1;if(d)c=before(o,x,out);else out[0]=step(o,x);for(int i=0;i<c;i++){U y=code(out[i]);if(!both&&y==code(goal)){*ok=1;return n;}int m=*slot(y);if(m==2-d){*ok=1;return n;}if(!m){put(y,1+d);push(&D[d][cls(out[i],view)],y);open[d]++;}}}}}

// reviewer: one operation at one open place at a time. how 0: open place by lot; 1: newest place (a walk). view 0/1: operations of parts still wrong first
typedef struct{U c;unsigned short m;}I2; typedef struct{I2*a;long t,c;}QI; static QI Z[2][4]; static void pushi(QI*q,U c,unsigned short m){if(!m)return;if(q->t==q->c){q->c=q->c?2*q->c:1024;q->a=realloc(q->a,sizeof(I2)*q->c);}q->a[q->t].c=c;q->a[q->t++].m=m;}
static void add(int d,P y,int view){if(!view){pushi(&Z[d][0],code(y),4095);return;}scored++;int k=0;unsigned short w=0;for(int i=0;i<3;i++)if(y.a[i]==goal.a[i])k++;else w|=15<<(4*i);if(d&&k==3)w=4095;pushi(&Z[d][k],code(y),w);if(k)pushi(&Z[d][k-1],code(y),4095&~w);}
static long go2(P st,int view,int how,int both,int*ok){static P out[4*MX];for(int d=0;d<2;d++)for(int i=0;i<4;i++)Z[d][i].t=0;wipe();scored=0;long n=0;int turn=0;add(0,st,view);put(code(st),1);if(both){add(1,goal,view);put(code(goal),2);}*ok=0;
 for(;;){int d=both?turn:0;turn=!turn;int k=3;while(k>=0&&!Z[d][k].t)k--;if(k<0){if(!both)return n;d=!d;k=3;while(k>=0&&!Z[d][k].t)k--;if(k<0)return n;}QI*q=&Z[d][k];long i=how?q->t-1:(long)(next()%(U)q->t);I2*it=q->a+i;int r=next()%__builtin_popcount(it->m);unsigned short m=it->m;while(r--)m&=m-1;int o=__builtin_ctz(m);P x=dec(it->c);it->m&=~(1<<o);if(!it->m)*it=q->a[--q->t];
  n++;int c=1;if(d)c=before(o,x,out);else out[0]=step(o,x);for(int j=0;j<c;j++){U y=code(out[j]);if(!both&&y==code(goal)){*ok=1;return n;}int mm=*slot(y);if(mm==2-d){*ok=1;return n;}if(!mm){put(y,1+d);add(d,out[j],view);}}}}
int main(int c,char**v){isops=!strcmp(v[1],"ops");S=atoi(v[2]);if(isops)nbad=atoi(v[3]);else E=atof(v[3]);int W=atoi(v[4]);seed=strtoull(v[5],0,10)*1000003+S*31+(U)(atof(v[3])*1000)*7+isops;key=malloc(8*cap);val=calloc(cap,1);
 // self check: before() is exactly the inverse of step()
 long bad=0,chk=0;
 for(int w=0;w<W;w++){ws=next();for(int o=0;o<B;o++){perm(T[o],IT[o]);perm(T2[o],IT2[o]);sec[o]=(o/H+1+(int)(next()%2))%3;}static P out[4*MX];
  for(int i=0;i<20;i++){P x=dec(next()%((U)S*S*S));int o=next()%B;P y=step(o,x);int n=before(o,y,out),f=0;for(int j=0;j<n;j++){f+=code(out[j])==code(x);bad+=code(step(o,out[j]))!=code(y);}bad+=f!=1;chk++;}
  P st;long r[5],sc[5];int ok[5];do{st=dec(next()%((U)S*S*S));goal=dec(next()%((U)S*S*S));if(code(st)==code(goal))continue;r[0]=go(st,0,1,1,ok);sc[0]=0;}while(code(st)==code(goal)||!ok[0]);
  r[1]=go(st,0,0,1,ok+1);r[2]=go(st,1,0,0,ok+2);sc[2]=scored;r[3]=go(st,1,1,0,ok+3);sc[3]=scored;r[4]=go(st,1,1,1,ok+4);sc[4]=scored;
  printf("%s %d %s %d lot2 %ld old2 %ld one_old %ld %ld one_lot %ld %ld both_view %ld %ld ok %d\n",v[1],S,v[3],w,r[0],r[1],r[2],sc[2],r[3],sc[3],r[4],sc[4],ok[0]+ok[1]+ok[2]+ok[3]+ok[4]);{U keep=seed;int k1,k2,k3,k4;long a=go2(st,0,0,1,&k1),b=go2(st,0,1,1,&k2),c1=go2(st,1,0,1,&k3),s1=scored,c2=go2(st,1,0,0,&k4),s2=scored;printf("X pairs %ld walk %ld view2_both %ld %ld view2_one %ld %ld ok %d\n",a,b,c1,s1,c2,s2,k1+k2+k3+k4);seed=keep;}fflush(stdout);}
 fprintf(stderr,"inverse check: %ld wrong of %ld\n",bad,chk);return 0;}
