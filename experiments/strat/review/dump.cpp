#define NOMAIN
#include "flat.cpp"
int spec(R&r,const Lib&B,int n){while(true){int i=B.st[n]+r()%(B.st[n+1]-B.st[n]);if(uses(B,i,0)&&uses(B,i,1))return i;}}
int main(int ac,char**av){int N=atoi(av[1]),T=atoi(av[2]);R r(atoi(av[3]));Lib B=lib(7,false),K=lib(1,false);
 vector<World>W={make(r,1,K,K,B,spec(r,B,3),N,T),make(r,2,K,K,B,spec(r,B,4),N,T)};
 for(auto&w:W){printf("{\"spec\":\"%s\",\"f\":[",str(B,w.spec,"x","y").c_str());for(int i=0;i<P;i++)printf("%s%d",i?",":"",w.d.f[i]);printf("],\"g\":[");for(int i=0;i<P;i++){printf("%s[",i?",":"");for(int j=0;j<P;j++)printf("%s%d",j?",":"",w.d.g[i][j]);printf("]");}
  auto pr=[&](const char*n,vector<V>&v){printf("],\"%s\":[",n);for(size_t i=0;i<v.size();i++)printf("%s[%d,%d,%d,%d]",i?",":"",v[i][0],v[i][1],v[i][2],v[i][3]);};pr("L",w.L);pr("T",w.T);printf("]}\n");}}
