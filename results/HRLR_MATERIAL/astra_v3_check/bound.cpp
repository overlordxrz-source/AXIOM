// build: clang++ -O3 -march=native -std=c++17 -o bound bound.cpp ; run: ./bound groups.txt 13 100
// Is there a choice of k elements that leaves fewer than T loops? Own branch and bound, whole numbers only (halves counted double).
// Bound: a loop served later needs a pair with a new element; pair with one new element: that element gets 2 half-points,
// pair with two new ones: each gets 1. So loops still to be won <= (sum of the m largest scores)/2.
#include <bitset>
#include <vector>
#include <algorithm>
#include <fstream>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <utility>
using namespace std; typedef bitset<1728> S;
int n,K,k,T; vector<vector<S>> B; vector<int> name; long long nodes=0; int best=1<<30; vector<int> bestset; time_t t0; bool cut=false;
void go(vector<char>&st,vector<int>&in,S cov){ // st 0 free 1 in 2 out
  if(cut)return; if((++nodes&1023)==0&&time(0)-t0>35){cut=true;return;}
  int left=K-cov.count(); if(left<best){best=left;bestset=in;}
  int m=k-in.size(); if(m==0)return;
  vector<pair<int,int>> sc; for(int t=0;t<n;t++)if(st[t]==0){S one=B[t][t],two; for(int b=0;b<n;b++){if(st[b]==1)one|=B[t][b]; else if(st[b]==0&&b!=t)two|=B[t][b];}
    one&=~cov; two&=~cov; two&=~one; sc.push_back({2*(int)one.count()+(int)two.count(),t});}
  if(sc.empty())return; sort(sc.rbegin(),sc.rend()); long s=0; for(int i=0;i<m&&i<(int)sc.size();i++)s+=sc[i].first;
  int lim=min(best,T); if(left-s/2>=lim)return;   // cannot get below what is asked
  int t=sc[0].second; S c=cov|B[t][t]; for(int b:in)c|=B[t][b];
  st[t]=1; in.push_back(t); go(st,in,c); in.pop_back(); st[t]=2; go(st,in,cov); st[t]=0;}
int main(int a,char**v){ifstream f(v[1]);k=atoi(v[2]);T=atoi(v[3]);f>>n>>K;name.resize(n);for(int&x:name)f>>x;B.assign(n,vector<S>(n));
 for(int i=0;i<K;i++){int q;f>>q;while(q--){int x,y;f>>x>>y;B[x][y][i]=1;B[y][x][i]=1;}}
 t0=time(0);vector<char>st(n,0);vector<int>in;go(st,in,S());
 printf("k %d, asked: fewer than %d left | best seen %d | nodes %lld | %s\n",k,T,best,nodes,cut?"BROKEN OFF, nothing proved":(best<T?"found":"none exists (search complete)"));
 if(best<T){sort(bestset.begin(),bestset.end());for(int x:bestset)printf("%d ",name[x]);puts("");}}
