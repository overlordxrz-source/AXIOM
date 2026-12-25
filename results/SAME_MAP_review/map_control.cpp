// Reviewer's own program for SAME_MAP section 2, written from the text.   map_own K PAIRS SEED
// "Wins somewhere" is decided exactly (cut the price triangle by all borders), not on a grid of prices.
// TABLE agreement: places of all methods between cheapest and dearest within tol, methods and resources renamed.
// MAP agreement (three winners): the same, but if two of the three regions do not touch, the map does not show how the two border differences compare; that factor is then free.
// OVERLAP: share of the price triangle (logarithmic, ratios up to e^14) with the same winner after bringing both to the same units.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
#include <functional>
#include <string>
using namespace std; typedef array<double,3> P3; typedef vector<P3> T; mt19937_64 g; normal_distribution<double> nd; uniform_real_distribution<double> un;
T places(T c){for(int s=0;s<3;s++){double lo=1e300,hi=-1e300; for(auto&r:c){lo=min(lo,r[s]);hi=max(hi,r[s]);} for(auto&r:c) r[s]=hi>lo?(r[s]-lo)/(hi-lo):0;} return c;}
double dot(const P3&a,const P3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];} P3 sub(const P3&a,const P3&b){return {a[0]-b[0],a[1]-b[1],a[2]-b[2]};}
double area(const vector<P3>&q){double a=0;for(size_t i=1;i+1<q.size();i++){P3 u=sub(q[i],q[0]),v=sub(q[i+1],q[0]);a+=fabs(u[0]*v[1]-u[1]*v[0]);}return a;}
bool wins(const T&c,int i){vector<P3> q={{1,0,0},{0,1,0},{0,0,1}};for(size_t j=0;j<c.size();j++)if((int)j!=i){P3 d=sub(c[j],c[i]);if(d[0]==0&&d[1]==0&&d[2]==0)return false;vector<P3> r;for(size_t a=0;a<q.size();a++){P3 A=q[a],B=q[(a+1)%q.size()];double x=dot(A,d),y=dot(B,d);if(x>=0)r.push_back(A);if((x>0&&y<0)||(x<0&&y>0)){double t=x/(x-y);r.push_back({A[0]+t*(B[0]-A[0]),A[1]+t*(B[1]-A[1]),A[2]+t*(B[2]-A[2])});}}q=r;if(q.size()<3)return false;}return area(q)>1e-13;}
bool all(const T&c){for(size_t i=0;i<c.size();i++)if(!wins(c,i))return false;return true;}
T draw(const string&m,int k){for(;;){T c(k);
  if(m=="hull"){T b(12);for(auto&r:b)for(double&x:r)x=exp(nd(g));T pb=places(b);c.clear();for(int i=0;i<12;i++)if(wins(pb,i))c.push_back(b[i]);if((int)c.size()!=k)continue;c=places(c);return c;}
  for(auto&r:c){double z[3];for(double&x:z)x=nd(g);double mu=(z[0]+z[1]+z[2])/3;for(int s=0;s<3;s++){
    if(m=="spread1")r[s]=exp(z[s]);else if(m=="spread3")r[s]=exp(3*z[s]);else if(m=="trade")r[s]=exp(2*(z[s]-mu));else if(m=="uniform")r[s]=un(g);else if(m=="count20")r[s]=1+(int)(20*un(g));
    else{double n=m=="grow100"?100:10000;r[s]=exp(.5*z[s])*pow(n,.5*(int)(5*un(g)));}}}
  c=places(c);if(all(c))return c;}}
// three winners: which one touches both others?  -1: all three regions meet in one inner point
int middle(const T&c){P3 a=sub(c[0],c[1]),b=sub(c[1],c[2]);P3 x={a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};if((x[0]>0&&x[1]>0&&x[2]>0)||(x[0]<0&&x[1]<0&&x[2]<0))return -1;
  for(int m=0;m<3;m++){int i=(m+1)%3,j=(m+2)%3;P3 d=sub(c[i],c[j]);bool touch=false;for(int s=0;s<3;s++){int t=(s+1)%3;if(d[s]*d[t]<0){P3 p={0,0,0};p[s]=fabs(d[t]);p[t]=fabs(d[s]);if(dot(p,sub(c[i],c[m]))<0)touch=true;}}if(!touch)return m;}return -2;}
int main(int c,char**v){int k=atoi(v[1]),n=atoi(v[2]);g.seed(atoi(v[3]));vector<int> pm(k);vector<vector<int>> PM;for(int i=0;i<k;i++)pm[i]=i;do PM.push_back(pm);while(next_permutation(pm.begin(),pm.end()));int Q[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  auto gap=[&](const T&a,const T&b,int q,double cut){double best=9;for(auto&p:PM){double w=0;for(int i=0;i<k&&w<=cut;i++)for(int s=0;s<3;s++)w=max(w,fabs(a[i][s]-b[p[i]][Q[q][s]]));best=min(best,w<=cut?w:9);}return best;};
  vector<P3> G;for(int a=0;a<=30;a++)for(int b=0;a+b<=30;b++)G.push_back({exp(14*(a/30.-1/3.)),exp(14*(b/30.-1/3.)),exp(14*((30-a-b)/30.-1/3.))});
  auto win=[&](const T&a,const P3&p){int w=0;for(int i=1;i<k;i++)if(dot(a[i],p)<dot(a[w],p))w=i;return w;};
  auto overlap=[&](const T&a,const T&b,int q){int m[8][8]={};for(auto&p:G){P3 r;for(int s=0;s<3;s++)r[Q[q][s]]=p[s];m[win(a,p)][win(b,r)]++;}int best=0;for(auto&p:PM){int z=0;for(int i=0;i<k;i++)z+=m[i][p[i]];best=max(best,z);}return best/(double)G.size();};
  if(c>4){for(string mo:{"spread1","spread3","trade","grow10000"}){int ch=0,rec=0,tab=0,same=0,m=3000;for(int z=0;z<m;z++){T a=draw(mo,3);int x=middle(a);if(x<0)continue;ch++;double t=exp(3*nd(g));T r=a;int i=(x+1)%3;for(int s=0;s<3;s++)r[i][s]=a[x][s]+t*(a[i][s]-a[x][s]);r=places(r);
      // the same visible borders? winner compared at every price, after undoing the change of units
      T r0=a;for(int s=0;s<3;s++)r0[i][s]=a[x][s]+t*(a[i][s]-a[x][s]);int bad=0;for(auto&p:G)bad+=win(a,p)!=win(r0,p);same+=!bad;
      P3 u={exp(nd(g)),exp(nd(g)),exp(nd(g))};T b(3);for(int w=0;w<3;w++)for(int s=0;s<3;s++)b[(w+1)%3][(s+2)%3]=5+u[s]*r[w][s];b=places(b);double w=9;for(int q=0;q<6;q++)w=min(w,gap(a,b,q,.1));tab+=w<=.05;bool ma=w<=.05;for(int e=-60;e<=60&&!ma;e++){double t=exp(e*.115);T h=a;for(int s=0;s<3;s++)h[i][s]=a[x][s]+t*(a[i][s]-a[x][s]);h=places(h);for(int q=0;q<6&&!ma;q++)if(gap(h,b,q,.05)<=.05)ma=true;}rec+=ma;}
    printf("control %s: chains %d | free factor changed at random leaves every winner unchanged in %.1f%% | such a pair is called the same MAP in %.1f%%, the same TABLE in %.1f%%\n",mo.c_str(),ch,100.*same/ch,100.*rec/ch,100.*tab/ch);}return 0;}
  vector<string> MO={"spread1","spread3","trade","uniform","count20","hull","grow100","grow10000"};
  for(auto&mo:MO){int t5=0,t10=0,f5=0,m5=0,mf5=0,o95=0,of95=0,ch=0;vector<double> ov;int nn=n;if(k>3)nn=n;
    for(int z=0;z<nn;z++){T a=draw(mo,k),b=draw(mo,k);double best=9,fix=gap(a,b,0,.1);best=fix;for(int q=1;q<6;q++)best=min(best,gap(a,b,q,.1));t5+=best<=.05;t10+=best<=.1;f5+=fix<=.05;double o=0,o0=0;if(z<30000){for(int q=0;q<6;q++){double y=overlap(a,b,q);o=max(o,y);if(!q)o0=y;}o95+=o>=.95;of95+=o0>=.95;if(best<=.05)ov.push_back(o);}
      if(k==3){int x=middle(a),y=middle(b);ch+=x>=0;bool ma=best<=.05,mf=fix<=.05;if(x>=0&&y>=0&&!(ma&&mf))for(int e=-60;e<=60;e++){double t=exp(e*.115);T r=a;int i=(x+1)%3;for(int s=0;s<3;s++)r[i][s]=a[x][s]+t*(a[i][s]-a[x][s]);r=places(r);if(!mf&&gap(r,b,0,.05)<=.05)mf=ma=true;for(int q=1;q<6&&!ma;q++)if(gap(r,b,q,.05)<=.05)ma=true;if(ma&&mf)break;}m5+=ma;mf5+=mf;}}
    sort(ov.begin(),ov.end());double N=nn/100.,O=min(nn,30000)/100.;printf("%d winners %-10s pairs %d | TABLE .05 %.3f%% .1 %.3f%% (names fixed .05 %.3f%%)",k,mo.c_str(),nn,t5/N,t10/N,f5/N);if(k==3)printf(" | regions not all touching %.0f%% | MAP .05 %.3f%% (names fixed %.3f%%)",ch/N,m5/N,mf5/N);
    printf(" | maps overlap 95%%: %.2f%% (names fixed %.2f%%)",o95/O,of95/O);if(ov.size())printf(" | overlap of the pairs whose tables agree: median %.2f, lowest %.2f (%zu pairs)",ov[ov.size()/2],ov[0],ov.size());puts("");fflush(stdout);}
  if(k==3){puts("same table measured twice, second time with noise: share recognised (within .05 | within .1)");for(double e:{.0,.01,.02,.05,.1,.2,.3}){printf("noise %4.0f%%:",100*e);for(string mo:{"spread1","spread3","trade"}){int a5=0,a10=0,m=20000;for(int z=0;z<m;z++){T c(3);for(;;){for(auto&r:c){double q[3];for(double&x:q)x=nd(g);double mu=(q[0]+q[1]+q[2])/3;for(int s=0;s<3;s++)r[s]=mo=="spread1"?exp(q[s]):mo=="spread3"?exp(3*q[s]):exp(2*(q[s]-mu));}if(all(places(c)))break;}T d=c;for(auto&r:d)for(double&x:r)x*=exp(e*nd(g));T A=places(c),B=places(d);double w=9;for(int q=0;q<6;q++)w=min(w,gap(A,B,q,.1));a5+=w<=.05+1e-12;a10+=w<=.1+1e-12;}printf("  %s %.0f%% | %.0f%%",mo.c_str(),a5*100./m,a10*100./m);}puts("");}}
}
