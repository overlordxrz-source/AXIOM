// For REVIEW_BORDERS_LAWS.md, claim (b): strategies that use the form of ONE problem (the word PROBLEM never occurs). Which of the eight forms with 3 or 4 words does each solve below the price of all pairs?
// 100 functions, 4 questions, scrambled tables, all entries kept. c++ -O3 -std=c++17 -w -I experiments/strat results/BORDERS/review/ways_cross.cpp -o X; ./X SMIN SMAX SEED
#define NOMAIN
#include "flat.cpp"
#include <set>
int find(const Lib&B,string s){for(int i=0;i<(int)B.e.size();i++)if(str(B,i,"x","y")==s)return i;exit(1);}
int main(int ac,char**av){Lib B=lib(7,false),K=lib(1,false);R r(atoi(av[3]));const char*F[]={"g(x,y)","g(y,x)","f(g(x,y))","f(g(y,x))","g(f(x),y)","g(y,f(x))","g(x,f(y))","g(f(y),x)"};vector<World>W,Y;vector<ll>pr;Pg all{};all.end=0;
 for(auto f:F){World w=make(r,1,K,K,B,find(B,f),100,4);World t=w;t.L.resize(12);t.T.clear();ll z=0;bool ok=true;for(int i=0;i<3;i++)t.T.push_back(evv(t,B,t.spec,t.L[3*i],t.L[5*i+1],nullptr,ok,z));Run q(w,true,1ll<<60);q.go(all);pr.push_back(q.u);W.push_back(w);Y.push_back(t);}
 map<int,ll>cnt;map<int,pair<double,string>>best;ll n=0;SW=false; // SW=false: PROBLEM is not a word of the language
 for(int s=atoi(av[1]);s<=atoi(av[2]);s++)each(s,[&](const Pg&p){if(p.end==0)return;n++;int m=0;double c=0;for(int i=0;i<8;i++){Run a(Y[i],true,40000);if(a.go(p)<3)continue;Run q(W[i],true,pr[i]);if(q.go(p)==4&&q.u<=pr[i])m|=1<<i,c+=(double)q.u/pr[i];}if(!m)return;c/=__builtin_popcount(m);cnt[m]++;if(!best.count(m)||c<best[m].first)best[m]={c,show(p)};});
 printf("strategies without the word PROBLEM, size %s to %s: %lld\n",av[1],av[2],n);for(auto&x:cnt){printf("%6lld solve exactly:",x.second);for(int i=0;i<8;i++)if(x.first>>i&1)printf(" %s",F[i]);printf(" | cheapest %.3f of all pairs: %s\n",best[x.first].first,best[x.first].second.c_str());}}
