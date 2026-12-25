// Reviewer's own count for gate L1, written from the text of LIFT.md (sections 1, 3), not from gate.cpp.
// usage: lift_own FAMILY ONEVALUE   ONEVALUE=1: loops with one running value are examined too (the text says "at most two running values")
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <algorithm>
#include <functional>
#include <unordered_set>
typedef long long L; const L NONE=-(1LL<<50), LIM=1000000; using V=std::vector<L>; using namespace std;
L word(char o,L a,L b){ bool na=a==NONE,nb=b==NONE;
  switch(o){case '+':return na||nb?NONE:a+b; case '*':return na||nb?NONE:a*b; case 'M':return na?b:nb?a:max(a,b); case 'm':return na?b:nb?a:min(a,b); case '?':return na?b:a; case '=':return a==b;} abort(); }
struct F{const char*name; string ops; vector<L> items; int half;};
int main(int c,char**v){
  vector<F> fam={{"num","+Mm",{-1,0,1,2},3},{"0/1","+*M=",{0,1},5},{"pick","?=*+",{0,1,2},3}}; F f=fam[atoi(v[1])]; bool one=atoi(v[2]);
  // all lists up to twice the half length, as strings of item numbers; index by map
  vector<vector<int>> W={{}}; map<vector<int>,int> id; vector<int> up(1,-1),last(1,-1); id[{}]=0;
  for(size_t i=0;i<W.size();i++) if((int)W[i].size()<2*f.half) for(size_t a=0;a<f.items.size();a++){auto w=W[i]; w.push_back(a); id[w]=W.size(); W.push_back(w); up.push_back(i); last.push_back(a);}
  int n=W.size(); vector<array<int,3>> P; for(int i=0;i<n;i++) if((int)W[i].size()<=f.half) for(int j=0;j<n;j++) if((int)W[j].size()<=f.half){auto w=W[i]; w.insert(w.end(),W[j].begin(),W[j].end()); P.push_back({i,j,id[w]});}
  // update rules: trees with 0, 1 or 2 words over leaves v x 0 1 none (h)
  struct T{int k; char o,p; int a,b,c;}; auto trees=[&](int leaves,int words){vector<T> t; for(int a=0;a<leaves;a++) t.push_back({0,0,0,a,0,0});
    for(char o:f.ops) for(int a=0;a<leaves;a++) for(int b=0;b<leaves;b++) t.push_back({1,o,0,a,b,0});
    if(words>1) for(char o:f.ops) for(char p:f.ops) for(int a=0;a<leaves;a++) for(int b=0;b<leaves;b++) for(int d=0;d<leaves;d++){t.push_back({2,o,p,a,b,d}); t.push_back({3,o,p,a,b,d});} return t;};
  auto usesh=[](const T&t){return t.a==5||(t.k>=1&&t.b==5)||(t.k>=2&&t.c==5);};
  auto play=[&](const T&t,L start,const V*h,V&r){ r.assign(n,0); r[0]=start; for(int i=1;i<n;i++){ L q[6]={r[up[i]],f.items[last[i]],0,1,NONE,h?(*h)[up[i]]:0},z;
      if(t.k==0) z=q[t.a]; else if(t.k==1) z=word(t.o,q[t.a],q[t.b]); else {L y=word(t.p,q[t.a],q[t.b]); z=t.k==2?word(t.o,y,q[t.c]):word(t.o,q[t.c],y);} if(z!=NONE&&(z>LIM||z<-LIM)) return false; r[i]=z;} return true;};
  L st[3]={0,1,NONE}; auto names=[&](const V&r){map<L,int> m; vector<int> p; for(L z:r) p.push_back(m.emplace(z,m.size()).first->second); return p;};
  set<V> single,help; V r; for(auto&t:trees(5,2)) for(L s:st) if(play(t,s,0,r)){ if(single.insert(r).second); if(t.k<2) help.insert(r);}
  set<vector<int>> comp; for(auto&s:single){auto p=names(s); if(*max_element(p.begin(),p.end())>0) comp.insert(p);} vector<vector<int>> C(comp.begin(),comp.end());
  set<vector<int>> loops; long big=0; if(one) for(auto&s:single){auto p=names(s); if(*max_element(p.begin(),p.end())>0) loops.insert(p);}
  auto T2=trees(6,2); unordered_set<string> quick; for(auto&h:help) for(auto&t:T2) if(usesh(t)) for(L s:st){ if(!play(t,s,&h,r)){big++; continue;} string key((char*)r.data(),n*8); size_t hh=hash<string>{}(key); if(!quick.insert(to_string(hh)).second) continue; if(!one&&single.count(r)) continue; loops.insert(names(r)); }
  printf("family %s one-value loops %s: lists %d pairs %zu single %zu helpers %zu companions %zu loops %zu (too large values: %ld tries)\n",f.name,one?"in":"out",n,P.size(),single.size(),help.size(),C.size(),loops.size(),big); fflush(stdout);
  // enough: value and companion of both halves fix value and companion of the whole
  auto enough=[&](const vector<int>&a,const vector<int>*b){ static vector<pair<uint64_t,uint64_t>> k; k.clear(); static vector<uint64_t> key; static vector<uint64_t> val; size_t N=16384*4; static vector<int> slot; slot.assign(N,-1); key.clear(); val.clear();
    for(auto&p:P){ uint64_t x=((uint64_t)a[p[0]]<<48)|((uint64_t)a[p[1]]<<32)|(b?((uint64_t)(*b)[p[0]]<<16)|(uint64_t)(*b)[p[1]]:0), y=((uint64_t)a[p[2]]<<32)|(b?(*b)[p[2]]:0); size_t q=(x*0x9E3779B97F4A7C15ULL)>>48; while(slot[q]>=0&&key[slot[q]]!=x) q=(q+1)%N; if(slot[q]<0){slot[q]=key.size(); key.push_back(x); val.push_back(y);} else if(val[slot[q]]!=y) return false; } return true;};
  vector<vector<int>> need; int free_=0,un=0; for(auto&l:loops){ if(enough(l,0)){free_++; continue;} vector<int> s; for(size_t i=0;i<C.size();i++) if(enough(l,&C[i])) s.push_back(i); if(s.empty()) un++; else need.push_back(s);} 
  double tot=0; for(auto&s:need) tot+=s.size(); printf("free %d, one companion enough %zu, none enough %d; chance among solvable %.4f, among all that need something %.4f\n",free_,need.size(),un,tot/need.size()/C.size(),tot/(need.size()+un)/C.size());
  // upper bound: greedy cover; lower bound: greedy packing of loops with disjoint companion sets, then exact by keeping minimal sets only
  sort(need.begin(),need.end()); need.erase(unique(need.begin(),need.end()),need.end()); vector<vector<int>> mn; for(auto&a:need){bool ok=true; for(auto&b:need) if(b.size()<a.size()&&includes(a.begin(),a.end(),b.begin(),b.end())) ok=false; if(ok) mn.push_back(a);}
  sort(mn.begin(),mn.end(),[](auto&a,auto&b){return a.size()<b.size();}); set<int> used; int pack=0; for(auto&a:mn){bool ok=true; for(int x:a) if(used.count(x)) ok=false; if(ok){pack++; used.insert(a.begin(),a.end());}}
  vector<vector<int>> left=mn; int cover=0; while(left.size()){map<int,int> m; for(auto&a:left) for(int x:a) m[x]++; int bx=max_element(m.begin(),m.end(),[](auto&a,auto&b){return a.second<b.second;})->first; cover++; vector<vector<int>> l2; for(auto&a:left) if(!binary_search(a.begin(),a.end(),bx)) l2.push_back(a); left=l2;}
  printf("mutually foreign loops: at least %d, at most %d\n",pack,cover);
}
