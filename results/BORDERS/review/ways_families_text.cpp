// How many families does the language hold up to size 16, by the wording printed in results/WIPE/ways_read.txt (keys erased, order of tables and stored letter kept)? Counting only, nothing is run.
// c++ -O3 -std=c++17 -w -I experiments/strat results/BORDERS/review/ways_families_text.cpp -o X; ./X SMAX
#define NOMAIN
#include "flat.cpp"
#include <set>
int main(int ac,char**av){set<string>exact,order;ll n=0;map<int,ll>sz;for(int s=4;s<=atoi(av[1]);s++)each(s,[&](const Pg&p){n++;string t;const char*k[]={"for value a: T[..]<-","for values a,b: T[..]<-","for values a,b: T[..,..]<-","for function x: T[..]<-","for functions x,y: T[..]<-"};vector<string>v;
  for(int i=0;i<p.ns;i++){t+=string(k[p.s[i].kind])+(p.s[i].kind==1||p.s[i].kind==2?(p.s[i].val?"b":"a"):"x")+"; ";v.push_back(k[p.s[i].kind]);}const char*e[]={"all pairs","loop x, from table","two items","pair from table"};t+=e[p.end];exact.insert(t);sort(v.begin(),v.end());string u;for(auto&x:v)u+=x+"; ";order.insert(u+e[p.end]);});
 printf("strategies %lld | families by printed wording (order and stored letter kept, one-key and two-key told apart) %zu | order and letter ignored %zu\n",n,exact.size(),order.size());for(auto&x:exact)puts(("  "+x).c_str());}
