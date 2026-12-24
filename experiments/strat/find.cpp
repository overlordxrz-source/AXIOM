// ./find REPEATS SEED   which languages let blind enumeration find a strategy better than trying all pairs, at what bill?
#include "strat.cpp"
int spec(R&r,const Lib&B,int n){while(true){int i=B.st[n]+r()%(B.st[n+1]-B.st[n]);if(uses(B,i,0)&&uses(B,i,1))return i;}}
int main(int ac,char**av){int rep=atoi(av[1]);R r(atoi(av[2]));Lib B=lib(7,false);
 for(int S=0;S<2;S++)for(int mem=0;mem<2;mem++){Lib K=lib(5,false,S),E=lib(5,true,S);for(int n:{3,4,5}){if(!mem&&n>3)continue;int ok=0;double tr=0,bl=0;map<string,int>sh;for(int k=0;k<rep;k++){vector<World>W={make(r,0,K,E,B,spec(r,B,n),60,4)};Found f=search(W,K,E,S?9:(n==5?10:n==4?9:mem?8:9),mem,r);ok+=f.ok;tr+=f.tried;bl+=f.bill;if(f.ok)sh[show(W[0],f.p)+"   for "+str(B,W[0].spec,"x","y")]++;}
   printf("problem as a word %d, memory M %d, formula of %d words: found %d of %d, strategies tried %.0f, bill %.2fM\n",S,mem,n,ok,rep,tr/rep,bl/rep/1e6);int c=0;for(auto&x:sh)if(c++<4)printf("     %d x %s\n",x.second,x.first.c_str());fflush(stdout);}}
 // two different formulas at once: does variety force a general strategy? then unchanged into other domains
 Lib K=lib(5,false,true),E=lib(5,true,true);map<string,int>sh;for(int k=0;k<rep;k++){vector<World>W={make(r,0,K,E,B,spec(r,B,3),60,4),make(r,0,K,E,B,spec(r,B,4),60,4)};Found f=search(W,K,E,9,true,r);if(!f.ok){printf("two formulas: nothing found\n");continue;}sh[show(W[0],f.p)]++;
  for(int kind=0;kind<3;kind++)for(int n:{3,5,7}){int s=0,t=0;ll u=0,b=0;for(int z=0;z<4;z++){World w=make(r,kind,K,E,B,spec(r,B,n),200,5);Out o=run(w,f.p,1ll<<60);s+=o.solved;t+=5;u+=o.cost;b+=brute(w);}printf("TRANSFER run %d tried %lld bill %.2fM kind %d words %d solved %d of %d cost %.0f all pairs %.0f\n",k,f.tried,f.bill/1e6,kind,n,s,t,u/20.,b/20.);}fflush(stdout);}
 for(auto&x:sh)printf("%d x %s\n",x.second,x.first.c_str());}
