// DING: the task of cross.py / grow.py written again from scratch in C++ (Accelerate for the matrix products), 5 to 10 times faster.
// build: clang++ -O3 -ffast-math -std=c++17 -DACCELERATE_NEW_LAPACK experiments/ding2/ding.cpp -framework Accelerate -o scratch/ding2/ding
// checked against torch in 64 bits by ding_check.py (one binary, REAL=double).   Usage: ding key=value ...   ( many jobs: ding @file , one job per line )
//   start=S          starting weights and circle, read from DIR/startS.bin (written by ding_export.py: the same numbers as cross.py's seed S)
//   practice=step|power|scram|other|none    step=N: size of the step (power is step=7)   loops=8
//   prand=0|r        0: all 59 symbols in every update of practice; r>0: a random half, drawn with seed r
//   pre= post= noise=    relative noise on all weights before / after practice, and its seed
//   draws=set:order,...  one direct phase each, from the same practised state     dir=2000 cap=8000
//   base=FILE graft=FILE:x+out  edit=remove:4+swap:4-13 keep=FILE memory=keep|zero   as in grow.py
//   updates=N        practise exactly N updates instead of stopping at 99%       tail=N   go on N updates after the stop rule is met
#include <Accelerate/Accelerate.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
#include <numeric>
#include <fstream>
#include <sstream>
#include <iostream>
#include <chrono>
#ifndef REAL
#define REAL float
#endif
typedef REAL R; using namespace std; typedef vector<R> V; typedef vector<int> I;
const int P=59,D=64,W=256; const int ox=0,ok=P*D,oa=2*P*D,oab=oa+W*2*D,ob=oab+W,obb=ob+D*W,oo=obb+D,N=oo+P*D;
static inline void gemm(bool ta,bool tb,int m,int n,int k,float al,const float*a,int la,const float*b,int lb,float be,float*c,int lc){cblas_sgemm(CblasRowMajor,ta?CblasTrans:CblasNoTrans,tb?CblasTrans:CblasNoTrans,m,n,k,al,a,la,b,lb,be,c,lc);}
static inline void gemm(bool ta,bool tb,int m,int n,int k,double al,const double*a,int la,const double*b,int lb,double be,double*c,int lc){cblas_dgemm(CblasRowMajor,ta?CblasTrans:CblasNoTrans,tb?CblasTrans:CblasNoTrans,m,n,k,al,a,la,b,lb,be,c,lc);}
struct Rng{ uint64_t s; Rng(uint64_t z):s(z*0x9E3779B97F4A7C15ull+0x1234567ull){for(int i=0;i<4;i++)next();} uint64_t next(){uint64_t z=(s+=0x9E3779B97F4A7C15ull); z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return z^(z>>31);} double u(){return (next()>>11)*0x1.0p-53;} int below(int n){return int((__uint128_t(next())*n)>>64);} double g(){double a=u(),b=u(); return sqrt(-2*log(a+1e-300))*cos(2*M_PI*b);} };
struct Net{ V th,m,v; int t=0; Net():th(N),m(N),v(N){} };
struct Work{ V H,Q,QA,U,Z,S,G,dZ,DQ,g; int B=0,L=0; void size(int b,int l){ if(b<=B&&l<=L) return; B=max(b,B); L=max(l,L); H.resize(size_t(B)*D*(L+1)); Q.resize(B*D); QA.resize(B*W); U.resize(size_t(B)*W*L); Z.resize(size_t(B)*W*L); S.resize(size_t(B)*P); G.resize(B*D); dZ.resize(B*W); DQ.resize(B*W); g.resize(N);} };
static void fwd(const V&th,const int*xi,const int*ki,int B,int L,Work&w){ w.size(B,L); const R*T=th.data();
  for(int i=0;i<B;i++){ memcpy(&w.H[i*D],T+ox+xi[i]*D,D*sizeof(R)); memcpy(&w.Q[i*D],T+ok+ki[i]*D,D*sizeof(R)); }
  for(int i=0;i<B;i++) memcpy(&w.QA[i*W],T+oab,W*sizeof(R)); gemm(false,true,B,W,D,1,w.Q.data(),D,T+oa+D,2*D,1,w.QA.data(),W);
  for(int l=0;l<L;l++){ R*h=&w.H[size_t(l)*B*D],*h2=h+size_t(B)*D,*u=&w.U[size_t(l)*B*W],*z=&w.Z[size_t(l)*B*W]; memcpy(u,w.QA.data(),size_t(B)*W*sizeof(R)); gemm(false,true,B,W,D,1,h,D,T+oa,2*D,1,u,W);
    for(int i=0;i<B*W;i++) z[i]=u[i]>0?u[i]:R(0); for(int i=0;i<B;i++) for(int d=0;d<D;d++) h2[i*D+d]=h[i*D+d]+T[obb+d]; gemm(false,true,B,D,W,1,z,W,T+ob,W,1,h2,D); } }
static void scores(const V&th,int B,int l,Work&w){ gemm(false,true,B,P,D,1,&w.H[size_t(l)*B*D],D,th.data()+oo,D,0,w.S.data(),P); }   // scores after l loops
// loss = mean over the loops with targets of the mean cross-entropy; y[l] = targets after loop l+1 or null. Gradient in w.g
static double back(const V&th,const int*xi,const int*ki,const vector<const int*>&y,int B,int L,Work&w){ const R*T=th.data(); fill(w.g.begin(),w.g.end(),R(0)); fill(w.G.begin(),w.G.begin()+B*D,R(0)); fill(w.DQ.begin(),w.DQ.begin()+size_t(B)*W,R(0)); int nl=0; for(auto p:y) nl+=p!=nullptr; double loss=0; R sc=R(1)/(R(B)*nl);
  for(int l=L-1;l>=0;l--){ R*h=&w.H[size_t(l)*B*D],*h2=h+size_t(B)*D,*z=&w.Z[size_t(l)*B*W];
    if(y[l]){ scores(th,B,l+1,w); for(int i=0;i<B;i++){ R*s=&w.S[i*P]; R mx=*max_element(s,s+P),q=0; R sy=s[y[l][i]]; for(int c=0;c<P;c++){ s[c]=exp(s[c]-mx); q+=s[c]; } loss+=(log(double(q))+mx-sy)*sc; R f=sc/q; for(int c=0;c<P;c++) s[c]*=f; s[y[l][i]]-=sc; }
      gemm(false,false,B,D,P,1,w.S.data(),P,T+oo,D,1,w.G.data(),D); gemm(true,false,P,D,B,1,w.S.data(),P,h2,D,1,&w.g[oo],D); }
    gemm(false,false,B,W,D,1,w.G.data(),D,T+ob,W,0,w.dZ.data(),W); for(int i=0;i<B*W;i++) if(!(z[i]>0)) w.dZ[i]=0;
    gemm(true,false,D,W,B,1,w.G.data(),D,z,W,1,&w.g[ob],W); for(int i=0;i<B;i++) for(int d=0;d<D;d++) w.g[obb+d]+=w.G[i*D+d];
    gemm(true,false,W,D,B,1,w.dZ.data(),W,h,D,1,&w.g[oa],2*D); for(int i=0;i<B*W;i++) w.DQ[i]+=w.dZ[i]; gemm(false,false,B,D,W,1,w.dZ.data(),W,T+oa,2*D,1,w.G.data(),D); }
  for(int i=0;i<B;i++) for(int j=0;j<W;j++) w.g[oab+j]+=w.DQ[i*W+j]; gemm(true,false,W,D,B,1,w.DQ.data(),W,w.Q.data(),D,1,&w.g[oa+D],2*D);
  gemm(false,false,B,D,W,1,w.DQ.data(),W,T+oa+D,2*D,0,w.Q.data(),D); for(int i=0;i<B;i++) for(int d=0;d<D;d++){ w.g[ox+xi[i]*D+d]+=w.G[i*D+d]; w.g[ok+ki[i]*D+d]+=w.Q[i*D+d]; } return loss; }
static void adam(Net&n,const V&g,double wd){ n.t++; const double lr=1e-3,b1=.9,b2=.98; R c1=lr/(1-pow(b1,n.t)),c2=1/sqrt(1-pow(b2,n.t)),dec=1-lr*wd,B1=b1,B2=b2,A1=1-b1,A2=1-b2,E=1e-8; R*p=n.th.data(),*m=n.m.data(),*v=n.v.data(); const R*q=g.data(); for(int i=0;i<N;i++){ m[i]=B1*m[i]+A1*q[i]; v[i]=B2*v[i]+A2*q[i]*q[i]; p[i]=p[i]*dec-c1*m[i]/(sqrt(v[i])*c2+E); } }
static string DIR_="scratch/ding2/starts";
static bool rd(const string&f,void*p,size_t n){ ifstream s(f,ios::binary); return bool(s.read((char*)p,n)); }
struct Start{ V th; I cyc,pos; }; static Start start(int s){ Start a; vector<float> f(N); a.cyc.resize(P); a.pos.resize(P); string b=DIR_+"/start"+to_string(s)+".bin"; ifstream q(b,ios::binary); if(!q.read((char*)f.data(),N*4)||!q.read((char*)a.cyc.data(),P*4)){ fprintf(stderr,"ERROR no start file %s\n",b.c_str()); exit(2);} a.th.assign(f.begin(),f.end()); for(int i=0;i<P;i++) a.pos[a.cyc[i]]=i; return a; }
static I qset(int sp){ I q(2950); string f=DIR_+"/set"+to_string(sp)+".bin"; if(!rd(f,q.data(),q.size()*4)){ fprintf(stderr,"ERROR no question set %s\n",f.c_str()); exit(2);} return q; }   // order of the pairs with k>8: index = place*58+k-1
static void shake(V&th,double eps,uint64_t seed){ if(!(eps>0)) return; Rng r(seed*7919+31337); int o[8]={ox,ok,oa,oab,ob,obb,oo,N}; for(int j=0;j<7;j++){ double m=0,s=0; int n=o[j+1]-o[j]; for(int i=o[j];i<o[j+1];i++) m+=th[i]; m/=n; for(int i=o[j];i<o[j+1];i++) s+=(th[i]-m)*(th[i]-m); s=sqrt(s/(n-1)); for(int i=o[j];i<o[j+1];i++) th[i]+=R(eps*s*r.g()); } }
static void coef(const R*T,const I&cyc,int f,double C[2][D]){ double k=sqrt(2./P); memset(C,0,sizeof(double)*2*D); for(int p=0;p<P;p++){ double c=k*cos(2*M_PI*f*p/P),s=k*sin(2*M_PI*f*p/P); const R*t=T+cyc[p]*D; for(int d=0;d<D;d++){ C[0][d]+=c*t[d]; C[1][d]+=s*t[d]; } } }
static void addw(R*T,const I&cyc,int f,double C[2][D],double sg){ double k=sqrt(2./P); for(int p=0;p<P;p++){ double c=k*cos(2*M_PI*f*p/P),s=k*sin(2*M_PI*f*p/P); R*t=T+cyc[p]*D; for(int d=0;d<D;d++) t[d]+=R(sg*(c*C[0][d]+s*C[1][d])); } }
static vector<double> power(const R*T,const I&cyc){ vector<double> r(29); for(int f=1;f<30;f++){ double C[2][D]; coef(T,cyc,f,C); double s=0; for(int j=0;j<2;j++) for(int d=0;d<D;d++) s+=C[j][d]*C[j][d]; r[f-1]=s; } return r; }
static string tops(const vector<double>&v,int n,double div){ I o(v.size()); iota(o.begin(),o.end(),0); sort(o.begin(),o.end(),[&](int a,int b){return v[a]>v[b];}); string s; char b[40]; for(int i=0;i<n;i++){ snprintf(b,40,"%s%d:%.2f",i?",":"",o[i]+1,v[o[i]]/div); s+=b; } return s; }
static vector<string> cut(const string&s,char c){ vector<string> r; string t; stringstream z(s); while(getline(z,t,c)) r.push_back(t); return r; }
static void save(const string&f,const Net&n,int pu,const I&cyc){ ofstream o(f,ios::binary); vector<float> a(n.th.begin(),n.th.end()),b(n.m.begin(),n.m.end()),c(n.v.begin(),n.v.end()); int h[2]={n.t,pu}; o.write((char*)h,8); o.write((char*)cyc.data(),P*4); for(auto*q:{&a,&b,&c}) o.write((char*)q->data(),N*4); }
static void load(const string&f,Net&n,int&pu,const I&cyc){ ifstream q(f,ios::binary); int h[2]; I c(P); vector<float> a(N); if(!q.read((char*)h,8)||!q.read((char*)c.data(),P*4)){ fprintf(stderr,"ERROR cannot read %s\n",f.c_str()); exit(2);} if(c!=cyc){ fprintf(stderr,"ERROR %s belongs to another circle\n",f.c_str()); exit(2);} n.t=h[0]; pu=h[1]; for(V*p:{&n.th,&n.m,&n.v}){ q.read((char*)a.data(),N*4); p->assign(a.begin(),a.end()); } }
int job(map<string,string> A){ auto get=[&](const char*k,const char*d){ auto i=A.find(k); return i==A.end()?string(d):i->second; }; auto num=[&](const char*k,double d){ auto i=A.find(k); return i==A.end()?d:atof(i->second.c_str()); }; auto T0=chrono::steady_clock::now();
  int S=num("start",201),PR=num("prand",0),dir=num("dir",2000),cap=num("cap",8000),L=num("loops",8),fixed=num("updates",-1),tail=num("tail",0),after=num("after",0); string kind=get("practice","step"); int st=kind=="power"?7:int(num("step",1)); uint64_t noise=num("noise",1);
  Start s0=start(S); I cyc=s0.cyc,pos=s0.pos; Net n; n.th=s0.th; Work w; shake(n.th,num("pre",0),noise); I x1(P),k0(P,0); iota(x1.begin(),x1.end(),0); int pu=0; double low=0,ploss=0; I SIG(L); iota(SIG.begin(),SIG.end(),1); if(kind=="scram"){ int q[8]={4,7,1,8,3,6,2,5}; if(L!=8){fprintf(stderr,"ERROR scram needs 8 loops\n"); return 2;} SIG.assign(q,q+8);} I pc=cyc,pp=pos; if(kind=="other"){ Rng r(500000+S); for(int i=P-1;i>0;i--) swap(pc[i],pc[r.below(i+1)]); for(int i=0;i<P;i++) pp[pc[i]]=i; }
  vector<I> y(L,I(P)); for(int j=0;j<L;j++) for(int a=0;a<P;a++) y[j][a]=pc[(pp[a]+(long long)SIG[j]*st)%P];
  auto right=[&](){ fwd(n.th,x1.data(),k0.data(),P,L,w); double lo=1; for(int j=0;j<L;j++){ scores(n.th,P,j+1,w); int c=0; for(int i=0;i<P;i++) c+=max_element(&w.S[i*P],&w.S[i*P]+P)-&w.S[i*P]==y[j][i]; lo=min(lo,double(c)/P); } return lo; };
  string base=get("base","");
  if(kind!="none"&&base.empty()){ Rng r(9000000ull+1000ull*S+PR); int i,stop=-1; I o=x1; for(i=0;i<20000;i++){ if(fixed>=0){ if(i>=fixed) break; } else { if(stop<0&&i>=5000) break; if(stop<0&&i%100==0&&right()>=.99) stop=i+tail; if(stop>=0&&i>=stop) break; }
      int B=P; const int*xi=x1.data(); if(PR){ B=P/2; for(int a=0;a<B;a++) swap(o[a],o[a+r.below(P-a)]); xi=o.data(); } vector<I> yy(L,I(B)); vector<const int*> yp(L); for(int j=0;j<L;j++){ for(int a=0;a<B;a++) yy[j][a]=y[j][xi[a]]; yp[j]=yy[j].data(); }
      fwd(n.th,xi,k0.data(),B,L,w); ploss=back(n.th,xi,k0.data(),yp,B,L,w); adam(n,w.g,.1); } pu=i; }
  if(!base.empty()) load(base,n,pu,cyc);
  if(kind!="none") low=right();
  string gr=get("graft",""); if(!gr.empty()){ size_t c=gr.rfind(':'); Net q; int z; load(gr.substr(0,c),q,z,cyc); auto pt=cut(gr.substr(c+1),'+'); map<string,vector<pair<int,int>>> rg={{"x",{{ox,ok}}},{"k",{{ok,oa}}},{"a",{{oa,ob}}},{"b",{{ob,oo}}},{"out",{{oo,N}}}}; for(auto&e:pt){ if(e=="memory"){ n.m=q.m; n.v=q.v; n.t=q.t; continue; } if(!rg.count(e)){ fprintf(stderr,"ERROR unknown part %s\n",e.c_str()); return 2;} for(auto&u:rg[e]) for(int i=u.first;i<u.second;i++){ n.th[i]=q.th[i]; n.m[i]=q.m[i]; n.v[i]=q.v[i]; } } }
  if(get("memory","keep")=="zero"){ fill(n.m.begin(),n.m.end(),R(0)); fill(n.v.begin(),n.v.end(),R(0)); n.t=0; }
  shake(n.th,num("post",0),noise); auto tx=power(&n.th[ox],cyc),to=power(&n.th[oo],cyc);
  string ed=get("edit",""); if(!ed.empty()) for(auto&e:cut(ed,'+')){ auto kz=cut(e,':'); auto z=cut(kz[1],'-'); for(int off:{ox,oo}){ R*T=&n.th[off]; if(kz[0]=="remove") for(auto&q:z){ double C[2][D]; int f=atoi(q.c_str()); coef(T,cyc,f,C); addw(T,cyc,f,C,-1); } else if(kz[0]=="swap"){ int f=atoi(z[0].c_str()),h=atoi(z[1].c_str()); double C[2][D],E[2][D]; coef(T,cyc,f,C); coef(T,cyc,h,E); addw(T,cyc,f,C,-1); addw(T,cyc,h,E,-1); addw(T,cyc,h,C,1); addw(T,cyc,f,E,1); } else { fprintf(stderr,"ERROR unknown edit %s\n",kz[0].c_str()); return 2; } } }
  string kp=get("keep",""); if(!kp.empty()) save(kp,n,pu,cyc); double ptime=chrono::duration<double>(chrono::steady_clock::now()-T0).count(); double nrm=0; for(R q:n.th) nrm+=q*q; nrm=sqrt(nrm);
  auto mean=[](const vector<double>&v){ double s=0; for(double q:v) s+=q; return s/v.size(); };
  for(auto&pr:cut(get("draws","11:0"),',')){ auto z=cut(pr,':'); int sp=atoi(z[0].c_str()),lk=atoi(z[1].c_str()); auto t1=chrono::steady_clock::now(); I q=qset(sp),xa,ka,ya,xt,kt,yt; auto put=[&](int id,I&a,I&b,I&c){ int p=id/58,k=id%58+1; a.push_back(cyc[p]); b.push_back(k); c.push_back(cyc[(p+k)%P]); }; for(int p=0;p<P;p++) for(int k=1;k<=8;k++) put(p*58+k-1,xa,ka,ya); for(int i=0;i<2950;i++) if(i<dir) put(q[i],xa,ka,ya); else put(q[i],xt,kt,yt);
    Net m=n; int M=xa.size(),H=M/2,U=xt.size(); Rng r(40000000ull+100000ull*S+1000ull*sp+lk); I o(M),bx(H),bk(H),by(H); iota(o.begin(),o.end(),0); int t[4]={-1,-1,-1,-1},nr[4]={-1,-1,-1,-1}; const double lev[4]={.10,.50,.80,.95}; int i=0; double acc=0; int stop=cap;
    for(;;i++){ if(i%50==0){ fwd(m.th,xt.data(),kt.data(),U,2,w); scores(m.th,U,2,w); int c=0,c1=0; for(int j=0;j<U;j++){ int a=max_element(&w.S[j*P],&w.S[j*P]+P)-&w.S[j*P]; int off=(pos[a]-pos[yt[j]]+P)%P; c+=off==0; c1+=off<=1||off==P-1; } acc=double(c)/U; for(int l=0;l<4;l++){ if(t[l]<0&&acc>=lev[l]) t[l]=i; if(nr[l]<0&&double(c1)/U>=lev[l]) nr[l]=i; } if(t[3]>=0&&stop==cap) stop=min(cap,t[3]+after); }
      if(i>=stop) break; for(int a=0;a<H;a++) swap(o[a],o[a+r.below(M-a)]); for(int a=0;a<H;a++){ bx[a]=xa[o[a]]; bk[a]=ka[o[a]]; by[a]=ya[o[a]]; } fwd(m.th,bx.data(),bk.data(),H,2,w); back(m.th,bx.data(),bk.data(),{nullptr,by.data()},H,2,w); adam(m,w.g,1.); }
    fwd(m.th,xt.data(),kt.data(),U,2,w); scores(m.th,U,2,w); vector<double> pf(P),F(29); for(int j=0;j<U;j++) for(int d=0;d<P;d++) pf[d]+=w.S[j*P+cyc[(pos[yt[j]]+d)%P]]/U; double sum=0; for(int f=1;f<30;f++){ double c=0; for(int d=0;d<P;d++) c+=pf[d]*cos(2*M_PI*f*d/P); F[f-1]=max(0.,c); sum+=F[f-1]; }
    auto sh=[](int v){ return v<0?string("none"):to_string(v); }; auto bn=[](const string&s){ size_t c=s.rfind('/'); return s.empty()?string("-"):c==string::npos?s:s.substr(c+1); };
    printf("DING start %d practice %s step %d loops %d prand %d pre %g post %g noise %llu base %s graft %s edit %s memory %s pupdates %d plow %.3f ploss %.4f norm %.2f split %d luck %d | t10 %s t50 %s t80 %s jump %s end %.3f | near10 %s near50 %s near80 %s near95 %s | waves %s | trace_out %s | trace_x %s | time %.1f+%.1f\n",S,kind.c_str(),st,L,PR,num("pre",0),num("post",0),(unsigned long long)noise,bn(base).c_str(),bn(gr).c_str(),ed.empty()?"-":ed.c_str(),get("memory","keep").c_str(),pu,low,ploss,nrm,sp,lk,sh(t[0]).c_str(),sh(t[1]).c_str(),sh(t[2]).c_str(),sh(t[3]).c_str(),acc,sh(nr[0]).c_str(),sh(nr[1]).c_str(),sh(nr[2]).c_str(),sh(nr[3]).c_str(),tops(F,5,sum).c_str(),tops(to,4,mean(to)).c_str(),tops(tx,4,mean(tx)).c_str(),ptime,chrono::duration<double>(chrono::steady_clock::now()-t1).count()); fflush(stdout); }
  return 0; }
int check(const char*f,int steps){ // file: int32 H, L, wd*1000, then theta (double), then H*(x,k) int32, then L*H targets int32 (-1 = no target at that loop); prints theta after `steps` updates as doubles on stdout
  ifstream q(f,ios::binary); int h[3]; q.read((char*)h,12); vector<double> a(N); q.read((char*)a.data(),N*8); I x(h[0]),k(h[0]); q.read((char*)x.data(),h[0]*4); q.read((char*)k.data(),h[0]*4); vector<I> y(h[1],I(h[0])); for(auto&c:y) q.read((char*)c.data(),h[0]*4); if(!q) return 2; Net n; n.th.assign(a.begin(),a.end()); Work w; vector<const int*> yp; for(auto&c:y) yp.push_back(c[0]<0?nullptr:c.data()); for(int i=0;i<steps;i++){ fwd(n.th,x.data(),k.data(),h[0],h[1],w); back(n.th,x.data(),k.data(),yp,h[0],h[1],w); adam(n,w.g,h[2]/1000.); } a.assign(n.th.begin(),n.th.end()); fwrite(a.data(),8,N,stdout); return 0; }
int main(int c,char**v){ if(c>3&&string(v[1])=="--check") return check(v[2],atoi(v[3])); vector<string> J; if(c==2&&v[1][0]=='@'){ ifstream f(v[1]+1); string l; while(getline(f,l)) if(!l.empty()&&l[0]!='#') J.push_back(l); } else { string l; for(int i=1;i<c;i++) l+=string(i>1?" ":"")+v[i]; J.push_back(l); } if(getenv("DING_STARTS")) DIR_=getenv("DING_STARTS"); int bad=0; for(auto&l:J){ map<string,string> A; for(auto&t:cut(l,' ')){ size_t e=t.find('='); if(e!=string::npos) A[t.substr(0,e)]=t.substr(e+1); else if(!t.empty()){ fprintf(stderr,"ERROR what is '%s'\n",t.c_str()); bad++; } } bad+=job(A)!=0; } return bad?1:0; }
