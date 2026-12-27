// reviewer's own count of the theorem on big.c's step rule (independent of basin.py): number of places from which the goal can be reached with only the first k parts open; goal fixed by lot, or end of a 2,000-step walk. Also: any places with at most k parts wrong (open set may change).
#define main main_big
#include "bigR.c"
#undef main
#define DO(NAME,COND) static long NAME(u64 goal,int k){clear();static Q q;q.h=q.t=0;push(&q,goal);put(goal,1);static u64 P[4096];while(q.h<q.t&&used<cap){u64 y=q.a[q.h++];for(int o=0;o<b;o++){int c=preds(o,y,P);for(int i=0;i<c;i++){u64 x=P[i];if(COND)if(!mark(x)){put(x,1);push(&q,x);}}}}return used;}
DO(fixedset,(o/h<k)&&x/pw[k]==goal/pw[k])
DO(anyset,g-right(x,goal)<=k)
int main(int c,char**v){int cells[][4]={{5,1,80,1},{5,1,80,2},{3,2,70,1},{4,3,90,1},{8,1,90,2},{5,3,90,2},{6,2,95,2}};cap=60000;HB=18;K=malloc(8ULL<<HB);M=malloc(1ULL<<HB);
 for(int q=0;q<7;q++){g=cells[q][0];h=cells[q][1];e=cells[q][2]/100.0;int k=cells[q][3];b=g*h;double mu=k*h*((1-e)+e*(k-1)/(g-1));for(int si=0;si<3;si++){s=(int[]){11,31,101}[si];s0=99+q*10+si;pw[0]=1;for(int i=1;i<9;i++)pw[i]=pw[i-1]*s;int n=q==5?60:(si==2?600:2000);int na=si==2?20:si==1?100:400;if(na>n)na=n;double S[3]={0},S2[3]={0};
  for(int w=0;w<n;w++){ws=rn();for(int o=0;o<b;o++){for(int i=0;i<s;i++)T[o][i]=i;for(int i=s-1;i>0;i--){int j=rr(i+1),x=T[o][i];T[o][i]=T[o][j];T[o][j]=x;}for(int i=0;i<s;i++)I[o][T[o][i]]=i;}
   u64 a=rl(pw[g]),z=a;for(int i=0;i<2000;i++)z=F(rr(b),z);long r[3]={fixedset(a,k),fixedset(z,k),w<na?anyset(a,k):0};for(int i=0;i<3;i++){S[i]+=r[i];S2[i]+=(double)r[i]*r[i];}}
  printf("g%d h%d e%.2f k%d s%d n%d mu %.3f bound %.2f | goal fixed %.2f +- %.2f | goal from walk %.2f +- %.2f | open set may change, goal fixed %.2f +- %.2f\n",g,h,e,k,s,n,mu,mu<1?1/(1-mu):INFINITY,S[0]/n,sqrt((S2[0]/n-S[0]/n*S[0]/n)/n),S[1]/n,sqrt((S2[1]/n-S[1]/n*S[1]/n)/n),S[2]/na,sqrt((S2[2]/na-S[2]/na*S[2]/na)/na));fflush(stdout);}}return 0;}
