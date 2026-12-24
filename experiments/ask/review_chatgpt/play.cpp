// The same world PLAYED question by question. The policies see only names, stored rules and yes/no. ./play LIVES SEED
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <vector>
using namespace std;typedef mt19937_64 R;const int P=31,K=961,B=12,D=12;int inv[31];
struct Oracle{int key,obj;long n=0;bool ask(int k,int b){n++;return k==key&&(obj>>b&1);}bool propose(int o){n++;return o==obj;}};
struct Rule{int a0,b0,a1,b1;};struct Link{int j,o,c,t;};
int pred(const vector<Rule>&S,const Link&l,int u0,int u1){int x0=l.o?u1:u0,x1=l.o?u0:u1;x0=(l.c*x0+l.t)%P;x1=(l.c*x1+l.t)%P;return(S[l.j].a0*x0+S[l.j].b0)%P*P+(S[l.j].a1*x1+S[l.j].b1)%P;}
// sweep keys in the order weight/2^r (ties at random); returns the key, or -1 if the object was the zero string (then the domain is solved but the key unknown)
int solve(Oracle&q,const vector<double>&w,bool zerofirst,R&g){if(zerofirst&&q.propose(0))return -1;vector<pair<double,int>>o;o.reserve(K*B);uniform_real_distribution<>U(0,1);vector<double>e(K);for(auto&x:e)x=U(g)*1e-9;for(int k=0;k<K;k++)if(w[k]>0)for(int r=0;r<B;r++)o.push_back({-(log2(w[k])-r+e[k]),k*B+r});sort(o.begin(),o.end());
 for(auto&z:o){int k=z.second/B,r=z.second%B;if(q.ask(k,r)){int s=1<<r;for(int b=r+1;b<B-1;b++)if(q.ask(k,b))s|=1<<b;if(r==B-1){if(!q.propose(s))exit(3);return k;}if(q.propose(s))return k;if(!q.propose(s|1<<(B-1)))exit(4);return k;}}
 if(zerofirst||!q.propose(0))exit(5);return -1;}
int main(int c,char**v){long n=atol(v[1]);R g(atol(v[2]));for(int i=1;i<P;i++)for(int j=1;j<P;j++)if(i*j%P==1)inv[i]=j;const char*nm[]={"store, trusts the list, zero first","store, trusts the list, zero last","store, half doubt, zero first","store, half doubt, zero last","form only, zero first until two keys are known","form only, zero last"};double s1[6]={0},s2[6]={0};
 for(long z=0;z<n;z++){vector<Rule>S(64);for(auto&r:S)r={1+(int)(g()%30),(int)(g()%P),1+(int)(g()%30),(int)(g()%P)};Link T{(int)(g()%64),(int)(g()%2),1+(int)(g()%30),(int)(g()%P)};int U[2][P];for(auto&u:U){for(int i=0;i<P;i++)u[i]=i;shuffle(u,u+P,g);}int ob[D];for(int&o:ob)o=g()%4096;
  for(int m=0;m<6;m++){long tot=0;vector<Link>L;bool have=false;double fr=1;vector<array<int,3>>pt;for(int d=0;d<D;d++){int u0=U[0][d],u1=U[1][d];Oracle q{pred(S,T,u0,u1),ob[d]};if(m>3&&T.o)swap(u0,u1); /* form only is told which name belongs to which half */vector<double>w(K,0.);
     if(m<4){if(!have)fill(w.begin(),w.end(),1.);else{for(auto&l:L)w[pred(S,l,u0,u1)]+=1./119040;if(m>1)for(auto&x:w)x+=fr/K;}}
     else{if(pt.empty())fill(w.begin(),w.end(),1.);else{vector<char>h0(P,0),h1(P,0);for(int h=0;h<2;h++){auto&H=h?h1:h0;if(pt.size()==1){for(int x=0;x<P;x++)H[x]=x!=(h?pt[0][2]%P:pt[0][2]/P);}else{int x0=pt[0][h],x1=pt[1][h],y0=h?pt[0][2]%P:pt[0][2]/P,y1=h?pt[1][2]%P:pt[1][2]/P,A=(y0-y1+P)*inv[(x0-x1+P)%P]%P;H[((A*((h?u1:u0)-x0+P))%P+y0)%P]=1;}}for(int k=0;k<K;k++)w[k]=h0[k/P]&&h1[k%P];}}
     int k=solve(q,w,(m==0||m==2)||(m==4&&pt.size()<2),g);tot+=q.n;if(k<0)continue;
     if(m<4){if(!have){have=true;fr/=K;for(int j=0;j<64;j++)for(int o=0;o<2;o++){int x0=(k/P-S[j].b0+P)*inv[S[j].a0]%P,x1=(k%P-S[j].b1+P)*inv[S[j].a1]%P,v0=o?u1:u0,v1=o?u0:u1;if(v0!=v1){int cc=(x0-x1+P)*inv[(v0-v1+P)%P]%P;if(cc)L.push_back({j,o,cc,((x0-cc*v0)%P+P)%P});}else if(x0==x1)for(int cc=1;cc<P;cc++)L.push_back({j,o,cc,((x0-cc*v0)%P+P)%P});}}
        else{fr/=K;vector<Link>M;for(auto&l:L)if(pred(S,l,u0,u1)==k)M.push_back(l);L=M;}if(L.empty())exit(6);}
     else pt.push_back({u0,u1,k});}
   s1[m]+=tot;s2[m]+=(double)tot*tot;}}
 for(int m=0;m<6;m++){double a=s1[m]/n;printf("%-48s %.1f +- %.1f\n",nm[m],a,1.96*sqrt((s2[m]/n-a*a)/n));}}
