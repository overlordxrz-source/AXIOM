// Own exact best policy for the family of PARTNER_UNSURE, written from its text, arithmetic mod a prime. usage: c_exact r
#include <vector>
#include <array>
#include <random>
#include <string>
#include <algorithm>
#include <numeric>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cassert>
using namespace std; typedef long long ll; typedef unsigned long long u64; const ll P=2147483647LL;
ll pw(ll a,ll e){ll r=1;a%=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;} ll inv(ll a){return pw(a,P-2);}
int r,n; struct World{int nv; vector<vector<ll>> Q; vector<vector<ll>> X; vector<ll> th;};
World mk(int r,bool sa,bool sb,mt19937_64&g){ int c=0; auto nw=[&]{return c++;}; int x[2],a[2],b[2]; x[0]=nw();a[0]=nw();b[0]=nw();x[1]=nw();a[1]=sa?a[0]:nw();b[1]=sb?b[0]:nw(); int y[2],z[2]; for(int s=0;s<2;s++){y[s]=c;c+=r-1;z[s]=c;c+=r-1;}
 World W;W.nv=c; auto zero=vector<ll>(c,0); for(int s=0;s<2;s++){ for(int side=0;side<2;side++){ int off=side?a[s]:b[s], own=side?b[s]:a[s], st=side?z[s]:y[s]; vector<vector<ll>> R(r,zero); for(int j=0;j<r-1;j++)R[j][st+j]=1; R[r-1][x[s]]+=1;R[r-1][off]+=1; for(int j=0;j<r-1;j++)R[r-1][st+j]=P-1; vector<ll> A=zero; A[own]+=1; for(int j=0;j<r;j++)for(int k=0;k<c;k++)A[k]=(A[k]+(j+1)*R[j][k])%P; for(auto&q:R)W.Q.push_back(q); W.Q.push_back(A);} }
 for(int s=0;s<2;s++){auto q=zero;q[x[s]]=1;W.X.push_back(q);} for(int k=0;k<c;k++)W.th.push_back(g()%P); return W;}
ll dotp(const vector<ll>&a,const vector<ll>&b){ll s=0;for(size_t i=0;i<a.size();i++)s=(s+a[i]*b[i])%P;return s;}
vector<array<int,4>> info; vector<array<array<bool,4>,4>> right_;
double L; double p[4]; vector<int> order_; vector<array<double,16>> V; vector<array<int,16>> pol;
double solve(){ for(int M:order_){ bool done[16]={0}; for(int t=0;t<4;t++){int B=info[M][t]; if(done[B])continue; done[B]=1; double m=0; for(int s=0;s<4;s++)if(B>>s&1)m+=p[s]; double best=1e18;int act=0; for(int w=0;w<4;w++)if(B>>w&1){double c=0; for(int s=0;s<4;s++)if((B>>s&1)&&!right_[M][s][w])c+=L*p[s]; if(c<best-1e-12){best=c;act=100+w;}} if(L*m<best-1e-12){best=L*m;act=104;}
   for(int i=0;i<n;i++)if(!(M>>i&1)){int N=M|1<<i; double c=m; bool dn[16]={0}; for(int s=0;s<4;s++)if(B>>s&1){int b=info[N][s]; if(!dn[b]){dn[b]=1;c+=V[N][b];}} if(c<best-1e-9){best=c;act=i;}} V[M][B]=best;pol[M][B]=act;}} return V[0][info[0][0]];}
string bill(){string o;for(int t=0;t<4;t++){int M=0;while(1){int a=pol[M][info[M][t]];if(a>=100){o+=to_string(__builtin_popcount(M))+((a<104&&right_[M][t][a-100])?"r ":"W ");break;}M|=1<<a;}}return o;}
int main(int c,char**v){ r=atoi(v[1]); n=4*r+4; mt19937_64 g(9); World W[4]={mk(r,1,1,g),mk(r,1,0,g),mk(r,0,1,g),mk(r,0,0,g)}; vector<ll> rd[4]; ll tr[4][2]; for(int t=0;t<4;t++){for(auto&q:W[t].Q)rd[t].push_back(dotp(q,W[t].th)); for(int s=0;s<2;s++)tr[t][s]=dotp(W[t].X[s],W[t].th);} assert((int)W[0].Q.size()==n);
 int N=1<<n; info.resize(N);right_.resize(N);V.resize(N);pol.resize(N);
 for(int M=0;M<N;M++){ int rk[4]; bool fit[4][4]; ll an[4][2][4]; bool fx[4][2]; for(int w=0;w<4;w++){int nv=W[w].nv; vector<vector<ll>> bs; vector<int> pv; for(int t=0;t<4;t++)fit[w][t]=1; auto red=[&](vector<ll>&q){for(size_t k=0;k<bs.size();k++){ll f=q[pv[k]]; if(f)for(int j=0;j<nv+4;j++)q[j]=(q[j]+(P-f)*bs[k][j])%P;}};
   for(int i=0;i<n;i++)if(M>>i&1){vector<ll> q=W[w].Q[i]; for(int t=0;t<4;t++)q.push_back(rd[t][i]); red(q); int h=-1; for(int j=0;j<nv;j++)if(q[j]){h=j;break;} if(h<0){for(int t=0;t<4;t++)if(q[nv+t])fit[w][t]=0;} else {ll f=inv(q[h]);for(auto&e:q)e=e*f%P;bs.push_back(q);pv.push_back(h);}} rk[w]=bs.size();
   for(int s=0;s<2;s++){vector<ll> q=W[w].X[s]; q.resize(nv+4,0); red(q); fx[w][s]=1; for(int j=0;j<nv;j++)if(q[j])fx[w][s]=0; for(int t=0;t<4;t++)an[w][s][t]=(P-q[nv+t])%P;}}
  for(int t=0;t<4;t++){info[M][t]=0; for(int w=0;w<4;w++){right_[M][t][w]=0; if(fit[w][t]&&rk[w]==rk[t]){info[M][t]|=1<<w; right_[M][t][w]=fx[w][0]&&fx[w][1]&&an[w][0][t]==tr[t][0]&&an[w][1][t]==tr[t][1];}}}}
 order_.resize(N);iota(order_.begin(),order_.end(),0);stable_sort(order_.begin(),order_.end(),[](int a,int b){return __builtin_popcount(a)>__builtin_popcount(b);});
 auto run=[&](double a,double b,double c2,double d,double l){p[0]=a;p[1]=b;p[2]=c2;p[3]=d;L=l;return solve();};
 int bad=0,cnt=0; for(double l:{4.*r+3,20.,50.,200.})for(double e:{.001,.01,.03,.06,.1,.2,.4,.7}){double x=run(1-e,0,0,e,l),f=min(2*r+2+e*l,3*r+2+e*r);cnt++;bad+=fabs(x-f)>1e-6;} printf("r %d: strangers only, differs from min(2r+2+eL, 3r+2+er) in %d of %d\n",r,bad,cnt);
 // point 3: value of a finder, best use of its word, against the formula
 int b3=0,c3=0,np=0; for(double l:{4.*r+3,20.,50.})for(double q:{.02,.1,.5,.8})for(double h:{.5,.8,1.})for(double f:{0.,.001,.01,.05,.2}){ double base=run(q,0,0,1-q,l), F=q*h+(1-q)*f, w=0; w+=F*run(q*h/F,0,0,(1-q)*f/F,l); double G=1-F; if(G>1e-12)w+=G*run(q*(1-h)/G,0,0,(1-q)*(1-f)/G,l); double gain=base-w, form=q*h*r-(1-q)*f*(l-2*r); bool blind=(1-q)*(l-r)<r; c3++; if(blind)continue; np++; if(fabs(gain-max(0.,form))>1e-6)b3++; } printf("   finder: best use of its word differs from max(0, p h r - (1-p) f (L-2r)) in %d of %d (%d more where trusting everybody is best)\n",b3,np,c3-np);
 // point 4: largest share e of false pairs at which pure trust (2r+2 readings, no check) is still best
 printf("   largest share of false pairs at which trusting is still best (scan):\n   L | strangers only, r/(L-r) | either half, equally often | only one known half | strangers and both halves, a third each\n");
 for(double l:{20.,50.,200.}){ double out[4]; for(int k=0;k<4;k++){double lo=0,hi=1; for(int it=0;it<30;it++){double e=(lo+hi)/2; double q[4]={1-e,0,0,0}; if(k==0)q[3]=e; if(k==1)q[1]=q[2]=e/2; if(k==2)q[1]=e; if(k==3)q[1]=q[2]=q[3]=e/3; double x=run(q[0],q[1],q[2],q[3],l); if(x>2*r+2+e*l-1e-7)lo=e;else hi=e;} out[k]=lo;} printf("   %g | %.4f (%.4f) | %.4f | %.4f | %.4f\n",l,out[0],r/(l-r),out[1],out[2],out[3]); }
 for(auto q:{array<double,5>{.97,.01,.01,.01,50},{.9,.05,.05,0,50},{.9,0,0,.1,50},{.97,0,0,.03,50},{.9,.1,0,0,50},{.8,.1,0,.1,50},{.8,0,0,.2,20}}){double x=run(q[0],q[1],q[2],q[3],q[4]); printf("   case (%.2f %.2f %.2f %.2f) L %g best %.4f readings %s\n",q[0],q[1],q[2],q[3],q[4],x,bill().c_str());}
}
