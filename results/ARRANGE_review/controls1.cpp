// own check of the four controls: number of different effects, and how often a piece forgets its start
#include <cstdio>
#include <vector>
#include <algorithm>
#include <random>
#include <cstdint>
using namespace std;typedef uint64_t u;const int P=10007;
int main(int ac,char**av){int only=atoi(av[1]);const char*nm[]={"cube","sumsquared","quad","maxmod","poly","atoi"};
 for(int k=only;k<=only;k++){vector<vector<int>>t(3,vector<int>(P));int it[6][3]={{0,1,2},{0,1,2},{1,2,3},{0,5000,9000},{0,1,2},{0,1,9}};
  for(int i=0;i<3;i++)for(int v=0;v<P;v++){long long x=it[k][i],V=v;t[i][v]=k==0?(V*V%P*V+x)%P:k==1?(V+x)*(V+x)%P:k==2?(V*V%P*x+1)%P:k==3?(max(V,x)*3+x)%P:k==5?(V*10+x)%P:0;}
  if(k==4){for(int i=0;i<3;i++)for(int v=0;v<P;v++)t[i][v]=(v*3+it[k][i])%P;} // poly without its power w: horner form
  int st[6]={1};for(int i=1;i<6;i++){int v=st[i-1];for(int j=0;j<3;j++)v=t[(i+j)%3][v];st[i]=v;} // starts that the loop really reaches from 1
  sort(st,st+6);printf("%s: starts %d %d %d %d %d %d\n  all lists of length n, different effects seen from these starts:",nm[k],st[0],st[1],st[2],st[3],st[4],st[5]);
  auto key=[&](const int*s){u h=0;for(int i=0;i<6;i++)h=(h^s[i])*0x9E3779B97F4A7C15ull,h^=h>>29;return h;};
  vector<vector<int>>cur={vector<int>(st,st+6)};for(int n=1;n<=12;n++){vector<vector<int>>nx;nx.reserve(cur.size()*3);vector<u>h;for(auto&c:cur)for(int i=0;i<3;i++){vector<int>d(6);for(int j=0;j<6;j++)d[j]=t[i][c[j]];h.push_back(key(d.data()));nx.push_back(d);}sort(h.begin(),h.end());long c=unique(h.begin(),h.end())-h.begin();if(n>=4)printf(" n=%d %ld/%zu",n,c,nx.size());cur.swap(nx);}printf("\n");
  mt19937_64 r(5);for(int n:{40}){long N=k<3?4000000:1000000;vector<u>h(N);for(long q=0;q<N;q++){int s[6];copy(st,st+6,s);for(int j=0;j<n;j++){auto&T=t[(r()>>33)%3];for(int i=0;i<6;i++)s[i]=T[s[i]];}h[q]=key(s);}sort(h.begin(),h.end());long c=unique(h.begin(),h.end())-h.begin();printf("  %ld random lists of %d items: %ld different effects seen\n",N,n,c);}
  printf("  share of random lists after which every one of the 10007 starts ends in the same place:");for(int n:{8,16,32,64,256,1024}){int c=0,N=n>200?20:40;double im=0;for(int q=0;q<N;q++){vector<char>S(P,1);vector<int>a(P);for(int v=0;v<P;v++)a[v]=v;for(int j=0;j<n;j++){auto&T=t[(r()>>33)%3];for(int&v:a)v=T[v];sort(a.begin(),a.end());a.erase(unique(a.begin(),a.end()),a.end());}c+=a.size()==1;im+=a.size();}printf(" n=%d %.2f (mean image %.0f)",n,c/(double)N,im/N);}printf("\n");fflush(stdout);}
}
