// reviewer's rivals on the author's own worlds (views.c included unchanged, its main renamed)
#define main main_author
#include "../../experiments/views/views.c"
#undef main
static long nnew; // places scored
static long vs(Mat V,int st,int goal){long n=0;nnew=0;memset(seen,0,NN);int hd[4]={0},tl[4]={0},tg[3];target(V,goal,tg);bk[0][tl[0]++]=st;seen[st]=1;for(;;){int k=3;while(k>=0&&hd[k]==tl[k])k--;if(k<0)return -1;int x=bk[k][hd[k]++];for(int o=0;o<B;o++){int y=F[o][x];n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;nnew++;int c=score(V,tg,y);bk[c][tl[c]++]=y;}}}}
static int *fb[4],*cb[4];
// both ends, each side a priority list. modes: forward by parts equal to goal under V (or plain), backward: 0 plain, 1 near goal, 2 near start. turn: smaller open list (author's rule) or strict alternation
static long bi(Mat V,int st,int goal,int fw,int bw,int alt){memset(seen,0,NN);nnew=0;int hf[4]={0},tf[4]={0},hb[4]={0},tb[4]={0},tg[3],ts[3];target(V,goal,tg);target(V,st,ts);long n=0;fb[0][tf[0]++]=st;cb[0][tb[0]++]=goal;seen[st]=1;seen[goal]=2;long of=1,oc=1;int turn=0;
 for(;;){if(!of&&!oc)return -1;int f=alt?(of&&(!oc||turn)):(of&&(!oc||of<=oc));turn=!turn;
  if(f){int k=3;while(hf[k]==tf[k])k--;int x=fb[k][hf[k]++];of--;for(int o=0;o<B;o++){int y=F[o][x];n++;if(seen[y]==2)return n;if(!seen[y]){seen[y]=1;int c=0;if(fw){c=score(V,tg,y);nnew++;}fb[c][tf[c]++]=y;of++;}}}
  else{int k=3;while(hb[k]==tb[k])k--;int x=cb[k][hb[k]++];oc--;for(int o=0;o<B;o++){n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(seen[y]==1)return n;if(!seen[y]){seen[y]=2;int c=0;if(bw){c=score(V,bw==1?tg:ts,y);nnew++;}cb[c][tb[c]++]=y;oc++;}}}}}}
// both ends, novelty: a place showing a symbol value (any of the 3 shown) not seen before on its side goes first
static long nov(Mat V,int st,int goal){static char nv[2][3][128];memset(nv,0,sizeof nv);memset(seen,0,NN);int hf[2]={0},tf[2]={0},hb[2]={0},tb[2]={0};long n=0;fb[0][tf[0]++]=st;cb[0][tb[0]++]=goal;seen[st]=1;seen[goal]=2;long of=1,oc=1;int z[3];
 #define NV(side,y) ({target(V,y,z);int q=0;for(int i=0;i<3;i++)if(!nv[side][i][z[i]]){nv[side][i][z[i]]=1;q=1;}q;})
 for(;;){if(!of&&!oc)return -1;if(of&&(!oc||of<=oc)){int k=hf[1]<tf[1];int x=fb[k][hf[k]++];of--;for(int o=0;o<B;o++){int y=F[o][x];n++;if(seen[y]==2)return n;if(!seen[y]){seen[y]=1;int c=NV(0,y);fb[c][tf[c]++]=y;of++;}}}
  else{int k=hb[1]<tb[1];int x=cb[k][hb[k]++];oc--;for(int o=0;o<B;o++){n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(seen[y]==1)return n;if(!seen[y]){seen[y]=2;int c=NV(1,y);cb[c][tb[c]++]=y;oc++;}}}}}}
// both ends with the true groups given free: words in rising order of groups only (sound where steps of different groups commute); looks never repeated; if it dies out, plain both ends is added
static unsigned short *mf,*mb;
static long canon(int st,int goal){memset(seen,0,NN);memset(mf,0,2L*NN);memset(mb,0,2L*NN);int *A=fb[0],*C=cb[0],*Ag=fb[1],*Cg=cb[1];int ha=0,ta=0,hc=0,tc=0;long n=0;static unsigned char*lf=0,*lb=0;if(!lf){lf=malloc(NN);lb=malloc(NN);}memset(lf,9,NN);memset(lb,9,NN);A[ta]=st;Ag[ta++]=0;C[tc]=goal;Cg[tc++]=2;lf[st]=0;lb[goal]=0;
 for(;;){int fa=ta-ha,fc=tc-hc;if(!fa&&!fc)break;if(fa&&(!fc||fa<=fc)){int x=A[ha],l=Ag[ha++];for(int o=0;o<B;o++)if(part[o]>=l&&!(mf[x]>>o&1)){mf[x]|=1<<o;int y=F[o][x];n++;if(lb[y]<9)return n;if(part[o]<lf[y]){lf[y]=part[o];if(ta<2*NN){A[ta]=y;Ag[ta++]=part[o];}}}}
  else{int x=C[hc],l=Cg[hc++];for(int o=0;o<B;o++)if(part[o]<=l&&!(mb[x]>>o&1)){mb[x]|=1<<o;n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(lf[y]<9)return n;if(2-part[o]<lb[y]){lb[y]=2-part[o];if(tc<2*NN){C[tc]=y;Cg[tc++]=part[o];}}}}}}
 return n+twoended(st,goal);}
// both ends, open places taken by lot (how=1) or newest first (how=2) instead of oldest first; knows nothing of any view
static long lotends(int st,int goal,int how){memset(seen,0,NN);int*A=fb[0],*C=cb[0];int na=0,nc=0;long n=0;A[na++]=st;C[nc++]=goal;seen[st]=1;seen[goal]=2;
 for(;;){if(!na&&!nc)return -1;if(na&&(!nc||na<=nc)){int i=how==1?rr(na):na-1,x=A[i];A[i]=A[--na];for(int o=0;o<B;o++){int y=F[o][x];n++;if(seen[y]==2)return n;if(!seen[y]){seen[y]=1;A[na++]=y;}}}
  else{int i=how==1?rr(nc):nc-1,x=C[i];C[i]=C[--nc];for(int o=0;o<B;o++){n++;for(int y=pre[o][x];y>=0;y=nxt[o][y]){if(seen[y]==1)return n;if(!seen[y]){seen[y]=2;C[nc++]=y;}}}}}}
static long vlot(Mat V,int st,int goal){long n=0;memset(seen,0,NN);int tl[4]={0},tg[3];target(V,goal,tg);bk[0][tl[0]++]=st;seen[st]=1;for(;;){int k=3;while(k>=0&&!tl[k])k--;if(k<0)return -1;int i=rr(tl[k]),x=bk[k][i];bk[k][i]=bk[k][--tl[k]];for(int o=0;o<B;o++){int y=F[o][x];n++;if(y==goal)return n;if(!seen[y]){seen[y]=1;int c=score(V,tg,y);bk[c][tl[c]++]=y;}}}}
#define GM(a) pow(10,(a)/W)
int main(int ac,char**av){p=atoi(av[1]);int W=atoi(av[2]);s0=strtoull(av[3],0,10)*1000003ULL+p;const char*k=av[4];double e=atof(av[5]);for(const char*z=av[4];*z;z++)s0=s0*131+*z;s0+=(u64)(e*1000);
 NN=p*p*p;for(int a=1;a<p;a++)for(int b=1;b<p;b++)if(a*b%p==1)iv[a]=b;for(int o=0;o<B;o++){F[o]=malloc(4L*NN);pre[o]=malloc(4L*NN);nxt[o]=malloc(4L*NN);}for(int i=0;i<4;i++){bk[i]=malloc(8L*NN);fb[i]=malloc(8L*NN);cb[i]=malloc(8L*NN);}mf=malloc(2L*NN);mb=malloc(2L*NN);seen=malloc(NN);seen2=malloc(3L*NN);dist=malloc(4L*NN);D=malloc(sizeof(int)*3*800);
 double a[16]={0};int ok=0;double nb[16]={0};
 for(int w=0;w<W;w++){world(k,e);lot(Msh);int st,goal,t;for(;;){st=rr(NN);memset(seen,0,NN);int*Q=bk[0];int h=0;t=0;Q[t++]=st;seen[st]=1;while(h<t){int x=Q[h++];for(int o=0;o<B;o++){int y=F[o][x];if(!seen[y]){seen[y]=1;Q[t++]=y;}}}if(t>1){goal=Q[1+rr(t-1)];break;}}
  Mat I;memset(I,0,sizeof I);for(int i=0;i<3;i++)I[i][i]=1;long l1;double q1;Mat H1;int k1=finder(0,H1,&l1,&q1);ok+=k1&&isview(H1);
  #define L10(x) log10((x)<1?1.0:(double)(x))
  long two=twoended(st,goal);double c[16];c[0]=two;c[1]=vs(I,st,goal);long hv=nnew;
  long vc,vn;if(k1){vc=vs(H1,st,goal);vn=nnew;}else{vc=two;vn=0;}
  c[2]=l1+q1+vc;c[3]=c[2]+3*vn;c[4]=c[2]+9*vn;
  c[5]=bi(Msh,st,goal,1,2,0);c[6]=nov(Msh,st,goal);c[7]=canon(st,goal);
  c[8]=bi(I,st,goal,1,0,1);c[9]=bi(I,st,goal,1,1,1);c[10]=bi(I,st,goal,1,1,0);
  if(k1){Mat V;memcpy(V,H1,sizeof V);c[11]=l1+q1+bi(V,st,goal,1,1,1);}else c[11]=l1+q1+two;c[12]=lotends(st,goal,1);c[13]=lotends(st,goal,2);(void)hv;
  c[14]=vlot(I,st,goal);c[15]=k1?l1+q1+vlot(H1,st,goal):l1+q1+two;for(int i=0;i<16;i++)a[i]+=L10(c[i]);}
 const char*nm[]={"both_ends","hidden_view","bill(author)","bill+3/place","bill+9/place","RIVAL_shown_both","RIVAL_novelty_both","RIVAL_groups_free_both","view_fw+plain_bw_alt","view_both_neargoal_alt","view_both_neargoal_small","bill_view_both","RIVAL_lot_both","RIVAL_newest_both","view_by_lot","bill_view_by_lot"};
 printf("%s %g p=%d W=%d vote %d",k,e,p,W,ok);for(int i=0;i<16;i++)printf(" | %s %.0f",nm[i],GM(a[i]));printf("\n");return 0;}
