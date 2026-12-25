// Independent check of BORDERS.md for REVIEW_BORDERS_LAWS.md. Different method from experiments/borders.py: every region is built by cutting the price triangle
// with half-planes (polygon clipping); borders and the order along the sides are read off the polygons. c++ -O2 -std=c++17 shape_review.cpp -o X; ./X TABLES [more]   more: also 5 and 7 strategies offered. (Left out: logs with sd 10 or Cauchy tails; there borders become shorter than the limit 1e-10 and the program sees 28 false shapes for three winners.)
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std; typedef long long ll_t; typedef mt19937_64 R; struct Pt{double x[3];int lab;}; // barycentric point; lab = what lies along the edge that starts here: -1,-2,-3 side of the triangle, j = region j
typedef vector<array<double,3>> Tab;
// polygon of region i
vector<Pt> region(const Tab&C,int i){vector<Pt>P={{{1,0,0},-1},{{0,1,0},-2},{{0,0,1},-3}};for(int j=0;j<(int)C.size();j++)if(j!=i){auto h=[&](const Pt&p){double s=0;for(int c=0;c<3;c++)s+=(C[j][c]-C[i][c])*p.x[c];return s;};
  vector<Pt>Q;int n=P.size();for(int k=0;k<n;k++){const Pt&a=P[k],&b=P[(k+1)%n];double u=h(a),v=h(b);auto cut=[&](int lab){double t=u/(u-v);Pt p;for(int c=0;c<3;c++)p.x[c]=a.x[c]+t*(b.x[c]-a.x[c]);p.lab=lab;return p;};
   if(u>=0){Q.push_back(a);if(v<0)Q.push_back(cut(j));}else if(v>=0){Pt p=cut(a.lab);if(v>0)Q.push_back(p);}}P=Q;if(P.size()<3)return{};}return P;}
double len(const Pt&a,const Pt&b){double s=0;for(int c=0;c<3;c++)s+=fabs(a.x[c]-b.x[c]);return s;}
// shape: smallest description over renamings of strategies (always) and of resources (if ren)
struct Map{int n;vector<vector<int>>side;vector<vector<char>>adj;}; // side[a*3+b] winners from corner a to corner b
Map mapof(const Tab&C){int k=C.size();vector<vector<Pt>>P(k);vector<int>id(k,-1);Map m;m.n=0;for(int i=0;i<k;i++){P[i]=region(C,i);double per=0;for(size_t z=0;z<P[i].size();z++)per+=len(P[i][z],P[i][(z+1)%P[i].size()]);if(per>1e-9)id[i]=m.n++;}
 m.adj.assign(m.n,vector<char>(m.n,0));m.side.resize(9);vector<pair<double,int>>on[3];
 for(int i=0;i<k;i++)if(id[i]>=0)for(size_t z=0;z<P[i].size();z++){auto&a=P[i][z],&b=P[i][(z+1)%P[i].size()];if(len(a,b)<1e-10)continue;if(a.lab>=0){if(id[a.lab]>=0)m.adj[id[i]][id[a.lab]]=m.adj[id[a.lab]][id[i]]=1;}else{int s=-1-a.lab;on[s].push_back({a.x[s]+b.x[s],id[i]});}}
 for(int s=0;s<3;s++){sort(on[s].rbegin(),on[s].rend());vector<int>v;for(auto&q:on[s])v.push_back(q.second);int a=s,b=(s+1)%3;m.side[a*3+b]=v;reverse(v.begin(),v.end());m.side[b*3+a]=v;}return m;}
string code(const Map&m,bool ren){string best;int r[3]={0,1,2};do{vector<int>nm(m.n,-1);int c=0;string h;const vector<int>*S[3]={&m.side[r[0]*3+r[1]],&m.side[r[1]*3+r[2]],&m.side[r[2]*3+r[0]]};for(auto s:S){for(int x:*s){if(nm[x]<0)nm[x]=c++;h+=char('A'+nm[x]);}h+='|';}
  vector<int>in;for(int i=0;i<m.n;i++)if(nm[i]<0)in.push_back(i);do{vector<int>q=nm;int d=c;for(int x:in)q[x]=d++;vector<string>e;for(int i=0;i<m.n;i++)for(int j=0;j<i;j++)if(m.adj[i][j]){int a=min(q[i],q[j]),b=max(q[i],q[j]);e.push_back({char('A'+a),char('A'+b)});}sort(e.begin(),e.end());string t=h;for(auto&x:e)t+=x;if(best.empty()||t<best)best=t;}while(next_permutation(in.begin(),in.end()));}while(ren&&next_permutation(r,r+3));return best;}
int main(int ac,char**av){int nt=atoi(av[1]);R r(20261225);normal_distribution<double>g;uniform_real_distribution<double>un;
 // logs of costs: c = level*a + sd*(z minus trade*mean of z); trade 1: the three logs add to a constant (a pure trade-off); level: common factor (dear in everything)
 struct D{const char*name;double sd,trade,level;int kind;};D ds[]={{"independent, sd 1 (theirs)",1,0,0,0},{"independent, sd .2",.2,0,0,0},{"independent, sd 3",3,0,0,0},{"costs uniform on 0..1",0,0,0,1},{"strict trade-off (logs sum to 0), sd 1",1,1,0,0},{"strict trade-off, sd 3",3,1,0,0},{"half trade-off, sd 1",1,.5,0,0},{"rise together (common factor sd 1, own sd .5)",.5,0,1,0}};
 {int ok=0;for(int t=0;t<500;t++){Tab C(7);for(auto&x:C)for(double&y:x)y=exp(g(r));auto E=C;shuffle(E.begin(),E.end(),r);int q[3]={0,1,2};shuffle(q,q+3,r);double s[3]={exp(g(r)),exp(g(r)),exp(g(r))};for(auto&x:E){auto y=x;for(int c=0;c<3;c++)x[c]=y[q[c]]*s[c];}ok+=code(mapof(C),true)==code(mapof(E),true);}printf("control: renamed, rescaled copy has the same shape: %d of 500\n",ok);
  int bad=0;for(int t=0;t<500;t++){Tab C(6);for(auto&x:C)for(double&y:x)y=exp(g(r));int n=mapof(C).n;vector<char>w(6,0);for(int a=0;a<=200;a++)for(int b=0;a+b<=200;b++){int bi=0;double bv=1e99;for(int i=0;i<6;i++){double v=C[i][0]*a+C[i][1]*b+C[i][2]*(200-a-b);if(v<bv)bv=v,bi=i;}w[bi]=1;}int c=0;for(char x:w)c+=x;bad+=c>n;}printf("control: a grid of 20,301 prices finds a winner that the polygons miss: %d of 500\n",bad);}
 for(auto&d:ds){map<int,map<string,ll_t>>T,U;map<int,map<int,map<string,ll_t>>>K;for(int k:ac>2?vector<int>{3,4,5,6,7,9,14,25}:vector<int>{2,3,4,6,9,14,25})for(int t=0;t<nt;t++){Tab C(k);for(auto&x:C){double z[3],m=0;for(double&v:z){v=d.kind==2?tan(M_PI*(un(r)-.5)):g(r);m+=v/3;}double L=d.level*g(r);for(int c=0;c<3;c++)x[c]=d.kind==1?un(r):exp(max(-300.,min(300.,L+d.sd*(z[c]-d.trade*m))));}Map m=mapof(C);if(m.n<3||m.n>7)continue;string a=code(m,true),b=code(m,false);T[m.n][a]++;U[m.n][b]++;K[m.n][k][a]++;}
  printf("\n%s\n",d.name);auto agree=[](map<string,ll_t>&m,ll_t&N){N=0;double s=0;for(auto&x:m)N+=x.second,s+=(double)x.second*(x.second-1);return N>1?s/((double)N*(N-1)):-1.;};
  for(auto&q:T){ll_t N,M;double a=agree(q.second,N),b=agree(U[q.first],M);if(N<200)continue;printf("  %d winners: %6lld tables, %5zu shapes, agree %.4f | resources keep their names: %5zu shapes, agree %.4f | agree by number offered:",q.first,N,q.second.size(),a,U[q.first].size(),b);for(auto&z:K[q.first]){ll_t N2;double c=agree(z.second,N2);if(N2>=150)printf(" %d:%.3f",z.first,c);}puts("");}
  fflush(stdout);}}
