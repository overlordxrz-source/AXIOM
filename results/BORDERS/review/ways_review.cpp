// For REVIEW_BORDERS_LAWS.md, claim (b). Uses the unchanged strategy language of experiments/strat/flat.cpp (its main is switched off) with an own main.
// c++ -O3 -std=c++17 -w -I experiments/strat results/BORDERS/review/ways_review.cpp -o X
// ./X forms N T SEED                       which formulas do the two practice worlds of the original program get?
// ./X list N T SEED APPEND SMIN SMAX F1 F2 listing as in the original, but the two practice worlds use the formulas F1 and F2 (same F twice = one form)
// ./X fam SMAX N T SEED APPEND F1 F2 CAP   families in the language, and families with a member that solves both worlds for at most CAP times the price of all pairs
#define NOMAIN
#include "flat.cpp"
#include <set>
int spec(R&r,const Lib&B,int n){while(true){int i=B.st[n]+r()%(B.st[n+1]-B.st[n]);if(uses(B,i,0)&&uses(B,i,1))return i;}}
int find(const Lib&B,string s){for(int i=0;i<(int)B.e.size();i++)if(str(B,i,"x","y")==s)return i;puts("no such formula");exit(1);}
// author's family rule: same tables (what the loop runs over, what is stored), same ending; keys erased. a and b only names, so the stored one is not told apart
string family(const Pg&p){const char*k[]={"values a: table","values a,b: table, one key","values a,b: table, two keys","functions x: table","pairs x,y: table"};string s;vector<string>v;for(int i=0;i<p.ns;i++)v.push_back(k[p.s[i].kind]);sort(v.begin(),v.end());for(auto&x:v)s+=x+"; ";
 return s+(p.end==0?"try all pairs":p.end==1?"loop x, partner from table":p.end==2?"both items from tables":"pair from table");}
string coarse(string s){for(string q:{", one key",", two keys"}){size_t i;while((i=s.find(q))!=string::npos)s.erase(i,q.size());}return s;}
int main(int ac,char**av){string m=av[1];Lib B=lib(7,false),K=lib(1,false);
 if(m=="forms"){int N=atoi(av[2]),T=atoi(av[3]);for(int app:{1,0}){R r(atoi(av[4]));auto a=make(r,1,K,K,B,spec(r,B,3),N,T);(void)a;}
  for(int app:{1,0}){R r(atoi(av[4]));vector<World>W={make(r,1,K,K,B,spec(r,B,3),N,T),make(r,app?2:1,K,K,B,spec(r,B,4),N,T)};printf("%d %d %d: %s and %s\n",N,T,app,str(B,W[0].spec,"x","y").c_str(),str(B,W[1].spec,"x","y").c_str());}return 0;}
 bool fam=m=="fam";int o=fam?1:0;int N=atoi(av[2+o]),T=atoi(av[3+o]),seed=atoi(av[4+o]);bool app=atoi(av[5+o]);int s0=fam?5:atoi(av[6]),s1=fam?atoi(av[2]):atoi(av[7]);int f1=find(B,av[fam?7:8]),f2=find(B,av[fam?8:9]);double CAP=fam?atof(av[9]):1;
 R r(seed);vector<World>W;W.push_back(make(r,1,K,K,B,f1,N,T));W.push_back(make(r,app?2:1,K,K,B,f2,N,T));
 World tiny=W[1];tiny.L.resize(min(N,12));tiny.T.clear();{ll z=0;bool ok=true;for(int i=0;i<3;i++)tiny.T.push_back(evv(tiny,B,tiny.spec,tiny.L[(3*i)%tiny.L.size()],tiny.L[(5*i+1)%tiny.L.size()],nullptr,ok,z));}
 Pg all{};all.end=0;ll pairs=0;for(auto&w:W){Run q(w,app,1ll<<60);q.go(all);pairs+=q.u;}
 if(fam){map<string,ll>A,Sv,Lo;map<string,string>ex;ll n=0;for(int s=s0;s<=s1;s++)each(s,[&](const Pg&p){n++;string f=family(p);A[f]++;{Run q(tiny,app,400000);if(q.go(p)<3)return;}ll u=0,c=(ll)(CAP*pairs);for(auto&w:W){Run q(w,app,c-u);int d=q.go(p);u+=q.u;if(d<T||u>c)return;}Sv[f]++;if(!Lo[f]||u<Lo[f])Lo[f]=u,ex[f]=show(p);});
  A["try all pairs"]=max(A["try all pairs"],1ll);set<string>ca,cs{"try all pairs"};for(auto&x:A)ca.insert(coarse(x.first));for(auto&x:Sv)cs.insert(coarse(x.first));
  printf("%lld strategies of size %d to %d | families in the language: %zu (%zu if one-key and two-key tables count as the same) | families with a member that solves both worlds for at most %.0f x all pairs: %zu (%zu), trying all pairs included\n",n,s0,s1,A.size(),ca.size(),CAP,Sv.size()+!Sv.count("try all pairs"),cs.size());
  vector<pair<ll,string>>v;for(auto&x:Lo)v.push_back({x.second,x.first});sort(v.begin(),v.end());for(auto&x:v)printf("  best %.3f of all pairs, %lld members solve: %s   e.g. %s\n",(double)x.first/pairs,Sv[x.second],x.second.c_str(),ex[x.second].c_str());return 0;}
 ll best=pairs;string win="try all pairs";string wf=win;vector<pair<ll,string>>top;ll n=0;for(int s=s0;s<=s1;s++){each(s,[&](const Pg&p){n++;{Run q(tiny,app,40000);if(q.go(p)<3)return;}ll u=0;for(auto&w:W){Run q(w,app,best-u);int d=q.go(p);u+=q.u;if(d<T||u>=best)return;}best=u;win=show(p);wf=family(p);});printf("N %d T %d app %d %s / %s | sizes up to %d: %.4f of all pairs (%lld): %s | %s\n",N,T,app,av[8],av[9],s,(double)best/pairs,best,win.c_str(),wf.c_str());fflush(stdout);}}
