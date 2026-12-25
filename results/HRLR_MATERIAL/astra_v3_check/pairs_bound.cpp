// build: clang++ -O3 -march=native -std=c++17 -o pb pairs_bound.cpp ; run: ./pb groups.txt 19 138
// Can k stored pairs leave fewer than T loops? Bound: what is still to be won <= sum of the m largest numbers of open loops per pair.
#include <bitset>
#include <vector>
#include <map>
#include <algorithm>
#include <fstream>
#include <cstdio>
#include <cstdlib>
#include <ctime>
using namespace std; typedef bitset<1728> S; vector<S> B; int K,k,T,best=1<<30; long long nodes=0; time_t t0; bool cut=false;
void go(vector<int> fr,int m,S open){ if(cut)return; if((++nodes&255)==0&&time(0)-t0>90){cut=true;return;}
  int left=open.count(); best=min(best,left); if(!m)return; int lim=min(best,T);
  vector<pair<int,int>> sc; for(int t:fr){int c=(B[t]&open).count(); if(c)sc.push_back({c,t});} sort(sc.rbegin(),sc.rend());
  for(size_t i=0;i<sc.size();i++){ int s=0; for(size_t j=i;j<i+m&&j<sc.size();j++)s+=sc[j].first; if(left-s>=min(best,T))return;
    vector<int> r; for(size_t j=i+1;j<sc.size();j++)r.push_back(sc[j].second); go(r,m-1,open&~B[sc[i].second]); if(cut)return; } }
int main(int a,char**v){ifstream f(v[1]);k=atoi(v[2]);T=atoi(v[3]);int n,x,y,q;f>>n>>K;for(int i=0;i<n;i++)f>>x;map<pair<int,int>,S>M;
 for(int i=0;i<K;i++){f>>q;while(q--){f>>x>>y;M[{x,y}][i]=1;}} for(auto&p:M)B.push_back(p.second);
 vector<int>fr;for(size_t i=0;i<B.size();i++)fr.push_back(i);S o;for(int i=0;i<K;i++)o[i]=1;t0=time(0);go(fr,k,o);
 printf("%zu pairs, k %d, asked: fewer than %d left | best seen %d | nodes %lld | %s\n",B.size(),k,T,best,nodes,cut?"BROKEN OFF, nothing proved":(best<T?"found":"none exists (search complete)"));}
