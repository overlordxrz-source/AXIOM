// LIFT: loops over a list, and the extra values ("companions") without which two halves cannot be put together.
// Values are whole numbers or "none" (NO).  Six words, all with two places: add, max, min, els (first one unless it is none), mul, eq (1 or 0).  max and min ignore none; add and mul pass it on.
#pragma once
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;typedef long long ll;typedef mt19937_64 R;const int NO=-1000000000,BIG=1000000;
enum{ADD,MAX,MIN,ELS,MUL,EQ,NOP};static const char*ON[]={"add","max","min","els","mul","eq"};
static inline int ap(int o,int a,int b){if(a!=NO&&b!=NO&&(o==MUL||o==ADD)){ll z=o==MUL?(ll)a*b:(ll)a+b;return z>500000000?500000000:z<-500000000?-500000000:(int)z;}switch(o){case ADD:return a==NO||b==NO?NO:a+b;case MAX:return a>b?a:b;case MIN:return a==NO?b:b==NO?a:a<b?a:b;case ELS:return a==NO?b:a;case MUL:return a==NO||b==NO?NO:a*b;default:return a==b;}}
struct E{int8_t n,o1,o2,l1,l2,l3,side;}; // n words: 0 leaf l1; 1 o1(l1,l2); 2 side 0: o1(o2(l1,l2),l3), side 1: o1(l3,o2(l1,l2))
static inline int ev(const E&e,const int*L){if(!e.n)return L[(int)e.l1];if(e.n==1)return ap(e.o1,L[(int)e.l1],L[(int)e.l2]);int z=ap(e.o2,L[(int)e.l1],L[(int)e.l2]);return e.side?ap(e.o1,L[(int)e.l3],z):ap(e.o1,z,L[(int)e.l3]);}
static string sh(const E&e,const vector<string>&N){if(!e.n)return N[e.l1];auto z=[&](int o,string a,string b){return string(ON[o])+"("+a+","+b+")";};if(e.n==1)return z(e.o1,N[e.l1],N[e.l2]);string y=z(e.o2,N[e.l1],N[e.l2]);return e.side?z(e.o1,N[e.l3],y):z(e.o1,y,N[e.l3]);}
static vector<E> exprs(int leaves,int mx,const vector<int>&ops){vector<E>v;for(int i=0;i<leaves;i++)v.push_back({0,0,0,(int8_t)i,0,0,0});if(mx>=1)for(int o:ops)for(int a=0;a<leaves;a++)for(int b=0;b<leaves;b++)v.push_back({1,(int8_t)o,0,(int8_t)a,(int8_t)b,0,0});
 if(mx>=2)for(int o:ops)for(int p:ops)for(int a=0;a<leaves;a++)for(int b=0;b<leaves;b++)for(int c=0;c<leaves;c++)for(int s=0;s<2;s++)v.push_back({2,(int8_t)o,(int8_t)p,(int8_t)a,(int8_t)b,(int8_t)c,(int8_t)s});return v;}
// all lists up to length D over the alphabet, numbered so that a list comes after its beginnings
struct Lists{vector<int>A;int k,D;vector<int>st,par,sym,len;vector<int>pu,pw,puw;int S;
 Lists(vector<int>a,int half):A(a),k(a.size()),D(2*half){st={0,1};int c=1;for(int d=1;d<=D;d++){c*=k;st.push_back(st.back()+c);}S=st[D+1];par.assign(S,-1);sym.assign(S,0);len.assign(S,0);for(int d=1;d<=D;d++)for(int i=st[d];i<st[d+1];i++){int r=i-st[d];par[i]=st[d-1]+r/k;sym[i]=A[r%k];len[i]=d;}
  int h=st[half+1];for(int u=0;u<h;u++)for(int w=0;w<h;w++){int p=1;for(int z=0;z<len[w];z++)p*=k;pu.push_back(u);pw.push_back(w);puw.push_back(st[len[u]+len[w]]+(u-st[len[u]])*p+(w-st[len[w]]));}}
};
typedef vector<int> Beh; // value of an accumulator on every list
static inline uint64_t hs(const Beh&b){uint64_t h=1469598103934665603ull;for(int x:b){h^=(uint32_t)x;h*=1099511628211ull;h^=h>>29;}return h;}
// partition only: which lists get the same value (names of the values do not matter)
static Beh part(const Beh&b){unordered_map<int,int>m;Beh r(b.size());for(size_t i=0;i<b.size();i++)r[i]=m.emplace(b[i],(int)m.size()).first->second;return r;}
