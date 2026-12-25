// Gate of research/designs/LIFT.md: how many different companions do ALL small loops need?   ./gate FAMILY SAMPLE SEED
// Loop: at most two running values; the first (helper) is updated with at most 1 word from itself, the item and constants; the second (answer) with at most 2 words from itself, the helper, the item and constants.
#include "lift.h"
struct Fam{const char*n;vector<int>ops,A;int half;};
int main(int c,char**v){vector<Fam>F={{"num",{ADD,MAX,MIN},{-1,0,1,2},3},{"bit",{ADD,MUL,MAX,EQ},{0,1},5},{"pick",{ELS,EQ,MUL,ADD},{0,1,2},3},{"all",{ADD,MAX,MIN,ELS,MUL,EQ},{-1,0,1,2},3}};Fam f=F[atoi(v[1])];int want=atoi(v[2]);R r(atoi(v[3]));Lists X(f.A,f.half);const int S=X.S;vector<int>C={0,1,NO};vector<string>CN={"0","1","none"};
 auto run=[&](const E&e,int init,const Beh*h,Beh&b){b.resize(S);b[0]=init;int L[6];for(int i=1;i<S;i++){L[0]=b[X.par[i]];L[1]=X.sym[i];L[2]=0;L[3]=1;L[4]=NO;if(h)L[5]=(*h)[X.par[i]];int z=ev(e,L);if(z>BIG||(z<-BIG&&z!=NO))return false;b[i]=z;}return true;};
 // running values without a helper: up to 2 words
 struct Acc{Beh b;string s;};vector<Acc>one,help;unordered_set<uint64_t>seen,ps;vector<string>N0={"v","x","0","1","none"},N1={"v","x","0","1","none","h"};Beh b;
 for(auto&e:exprs(5,2,f.ops))for(int i=0;i<3;i++)if(run(e,C[i],nullptr,b)&&seen.insert(hs(b)).second){Acc a{b,"v="+CN[i]+"; v<-"+sh(e,N0)};if(e.n<2)help.push_back(a);one.push_back(a);}
 // companions: one per partition, constants left out
 vector<Acc>aux;for(auto&a:one){Beh p=part(a.b);if(*max_element(p.begin(),p.end())==0)continue;if(ps.insert(hs(p)).second)aux.push_back({p,a.s});}
 printf("family %s: lists %d, pairs %zu | running values without helper %zu (helpers with 1 word %zu) | different as companions %zu\n",f.n,S,X.pu.size(),one.size(),help.size(),aux.size());fflush(stdout);
 // all answers with a helper; reservoir sample of the different ones
 struct Pr{Beh b;int h;string s;};vector<Pr>P;unordered_set<uint64_t>fs;ll tot=0,dif=0;auto ex=exprs(6,2,f.ops);for(size_t h=0;h<help.size();h++)for(auto&e:ex){bool u=e.n==0?false:e.n==1?(e.l1==5||e.l2==5):(e.l1==5||e.l2==5||e.l3==5);if(!u)continue;for(int i=0;i<3;i++){tot++;if(!run(e,C[i],&help[h].b,b))continue;if(seen.count(hs(b)))continue;Beh p=part(b);if(!fs.insert(hs(p)).second)continue;dif++;string s="h:"+help[h].s.substr(0,2)+help[h].s.substr(2)+" | v="+CN[i]+"; v<-"+sh(e,N1);if((int)P.size()<want)P.push_back({p,(int)h,s});else{ll j=r()%dif;if(j<want)P[j]={p,(int)h,s};}}}
 printf("loops with a helper %lld, different answers %lld, looked at %zu\n",tot,dif,P.size());fflush(stdout);
 // closed? the values of both halves decide the value of the whole, for every member of Z
 struct K{int a[8];};const int M=X.pu.size();vector<int>ord(M);for(int i=0;i<M;i++)ord[i]=i;shuffle(ord.begin(),ord.end(),r);
 auto closed=[&](const vector<const Beh*>&Z){static unordered_map<string,int>T;T.clear();int m=Z.size();char k[64];for(int q=0;q<M;q++){int i=ord[q];for(int z=0;z<m;z++){int a=(*Z[z])[X.pu[i]],b=(*Z[z])[X.pw[i]];memcpy(k+8*z,&a,4);memcpy(k+8*z+4,&b,4);}auto it=T.emplace(string(k,8*m),i);if(!it.second){int j=it.first->second;for(int z=0;z<m;z++)if((*Z[z])[X.puw[i]]!=(*Z[z])[X.puw[j]])return false;}}return true;};
 vector<vector<int>>sol(P.size());int n0=0,n1=0,n2=0,nh=0;vector<int>need;vector<Beh>hp;for(auto&h:help)hp.push_back(part(h.b));
 for(size_t p=0;p<P.size();p++){if(closed({&P[p].b})){n0++;continue;}for(size_t a=0;a<aux.size();a++)if(closed({&P[p].b,&aux[a].b}))sol[p].push_back(a);if(sol[p].size()){n1++;need.push_back(p);}else if(closed({&P[p].b,&hp[P[p].h]}))nh++;else n2++;}
 printf("answers that need nothing extra %d | one companion is enough %d | not solved by one companion %d (%d)\n",n0,n1,n2,nh);
 // greedy cover: how few companions serve all; and mutually foreign answers: greedy choice of loops of which none can use a companion that works for another
 vector<int>left=need;int cover=0;vector<pair<int,int>>top;while(left.size()){vector<int>cnt(aux.size());for(int p:left)for(int a:sol[p])cnt[a]++;int a=max_element(cnt.begin(),cnt.end())-cnt.begin();top.push_back({cnt[a],a});vector<int>l2;for(int p:left)if(find(sol[p].begin(),sol[p].end(),a)==sol[p].end())l2.push_back(p);left=l2;cover++;}
 vector<int>by=need;sort(by.begin(),by.end(),[&](int a,int b){return sol[a].size()<sol[b].size();});vector<int>ind;for(int p:by){bool ok=true;for(int q:ind){for(int a:sol[p])if(find(sol[q].begin(),sol[q].end(),a)!=sol[q].end()){ok=false;break;}if(!ok)break;}if(ok)ind.push_back(p);}
 printf("companions that serve all (greedy) %d | loops with pairwise no common companion (greedy) %zu\n",cover,ind.size());ll s=0;for(int p:need)s+=sol[p].size();if(need.size())printf("a random companion works for a loop with chance %.4f\n",(double)s/need.size()/aux.size());
 for(size_t i=0;i<top.size()&&i<25;i++)printf("  serves %d more: %s\n",top[i].first,aux[top[i].second].s.c_str());for(size_t i=0;i<ind.size()&&i<8;i++)printf("  foreign loop: %s  (companions %zu, e.g. %s)\n",P[ind[i]].s.c_str(),sol[ind[i]].size(),aux[sol[ind[i]][0]].s.c_str());
}
