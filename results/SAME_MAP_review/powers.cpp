// costs known only as powers 0, 1/2, 1, 3/2, 2 of the size: how often are two tables the same after a change of units (constant added to a column)?   Winner: smallest of max over resources (cost power + price power), strictly, for some price powers
#include <cstdio>
#include <random>
#include <algorithm>
#include <array>
#include <vector>
using namespace std; int main(){mt19937_64 g(3);typedef array<array<int,3>,3> T;auto draw=[&]{for(;;){T c;for(auto&r:c)for(int&x:r)x=4*(g()%5);bool w[3]={};for(int a=-40;a<=40;a++)for(int b=-40;b<=40;b++){int v[3];for(int i=0;i<3;i++)v[i]=max(c[i][0]+a,max(c[i][1]+b,c[i][2]));for(int i=0;i<3;i++)if(v[i]<v[(i+1)%3]&&v[i]<v[(i+2)%3])w[i]=true;}if(w[0]&&w[1]&&w[2]){for(int s=0;s<3;s++){int m=min(c[0][s],min(c[1][s],c[2][s]));for(int i=0;i<3;i++)c[i][s]-=m;}return c;}}};
 int n=20000,hit=0,fix=0;vector<T> A(n),B(n);for(auto&a:A)a=draw();for(auto&b:B)b=draw();int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};auto same=[&](const T&a,const T&b,int q){for(auto&p:P){bool ok=true;for(int i=0;i<3&&ok;i++)for(int s=0;s<3;s++)if(a[i][s]!=b[p[i]][P[q][s]]){ok=false;break;}if(ok)return true;}return false;};
 for(int z=0;z<n;z++){bool f=same(A[z],B[z],0),h=f;for(int q=1;q<6&&!h;q++)h=same(A[z],B[z],q);hit+=h;fix+=f;}printf("powers, three winners: same table %.3f%% (names fixed %.3f%%) of %d pairs\n",100.*hit/n,100.*fix/n,n);
 // all pairs of A x B instead of the 20,000 matched ones, for a steadier figure
 long H=0,N=0;for(int i=0;i<3000;i++)for(int j=0;j<3000;j++){bool h=false;for(int q=0;q<6&&!h;q++)h=same(A[i],B[j],q);H+=h;N++;}printf("all pairs of 3,000 x 3,000: %.3f%%\n",100.*H/N);}
