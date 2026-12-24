s=open('/Users/overlord/Projects/AXIOM/experiments/strat/boot2.cpp').read()
# instrumentation: split of join bill
s=s.replace('const ll LIM=400000000;','const ll LIM=400000000;ll sg[4]={0},sj[4]={0},st_[4]={0};int nt[4]={0};size_t ks[4]={0},es_[4]={0};')
s=s.replace('for(int arm=0;arm<4;arm++){ll u=0;','for(int arm=0;arm<4;arm++){ll u=0;ll tb=0;auto T0=[&](const Ls&k,int i,const Ls&e,int j,ll&u){ll a=u;bool r=test(k,i,e,j,u);tb+=u-a;nt[arm]++;return r;};')
a,b=s.split('for(int arm=0;arm<4;arm++)',1)
b=b.replace('d=test(k,i,e,0,u)','d=T0(k,i,e,0,u)').replace('d=test(k,x.first,e,x.second,u)','d=T0(k,x.first,e,x.second,u)')
b=b.replace('g.go(J);u+=g.u;','g.go(J);u+=g.u;sj[arm]+=g.u;')
b=b.replace('bill[arm]=d?u:-u;','bill[arm]=d?u:-u;st_[arm]=tb;ks[arm]=k.h.size();es_[arm]=e.h.size();')
end='printf(" | join %s\\n",how[3].c_str());fflush(stdout);}}'
assert end in b
new=r'''printf(" | join %s\n",how[3].c_str());
  {R r2(987654321ull+1000*atoi(av[3])+z);V a2,b2;for(int q=0;q<4;q++){a2[q]=r2()%P;b2[q]=r2()%P;}ll z2=0;bool ok2=true;V s2=evv(w,Bs,sp,a2,b2,nullptr,ok2,z2);
  // second solved example, only for matches, charged by words and places
  auto two=[&](const Ls&k,int i,const Ls&e,int j,ll&u){for(int q=0;q<4;q++){u+=k.h[i].n+e.h[j].n+1;if(val(val,k,i,a2[q],b2[q])!=val(val,e,j,s2[q],a2[q]))return false;}return true;};
  auto chain=[&](Ls&e,ll&u){e.h.push_back({0,0,0,1,true,st});u+=4;e.st.push_back(1);for(int i=1;i<n;i++){V v;for(int q=0;q<4;q++)v[q]=F[e.h[i-1].s[q]];e.h.push_back({6,i-1,0,i+1,true,v});u+=4;e.st.push_back(i+1);}};
  auto runJ=[&](const Ls&k,const Ls&e,ll&u){World q;q.d=w.d;for(int i=0;i<P;i++)for(int j=0;j<P;j++)q.d.g[i][j]=i==j;q.B=B;q.K=q.E=K1;for(int i=B.st[3];i<B.st[4];i++)if(str(B,i,"x","y")=="g(x,y)")q.spec=i;vector<int>id;for(int j=0;j<(int)e.h.size();j++)if(e.h[j].t){id.push_back(j);q.L.push_back(e.h[j].s);}YL.clear();for(auto&x:k.h)YL.push_back(x.s);q.T={V{1,1,1,1}};vector<pair<int,int>>a,m;ALL=&a;Run g(q,true,1ll<<60);g.go(J);u+=g.u;ALL=nullptr;YL.clear();for(auto&x:a)m.push_back({x.second,id[x.first]});return m;};
  auto runH=[&](const Ls&k,const Ls&e,ll&u){unordered_map<V,vector<int>,H4>t;for(int i=0;i<(int)k.h.size();i++){t[k.h[i].s].push_back(i);u+=4;}vector<pair<int,int>>m;for(int j=0;j<(int)e.h.size();j++)if(e.h[j].t){u+=4;auto it=t.find(e.h[j].s);if(it!=t.end())for(int i:it->second){u+=4;m.push_back({i,j});}}return m;};
  printf("X words %d outer %d",n,outer);printf(" gap %lld join %lld joinruns %lld jointests %lld njt %d K %zu E %zu",bill[0],bill[3],sj[3],st_[3],nt[3],ks[3],es_[3]);
  // peel (scan / index), one or two examples. gap2 = gap with second example
  for(int two2=0;two2<2;two2++)for(int mode=0;mode<3;mode++){ll u=mode==2?0:2*P;Ls k,e;k.rd=false;e.rd=true;chain(e,u);if(mode==2){u=4;}bool d=false;while(!d&&u<LIM&&(int)k.st.size()<=n){size_t z0=k.h.size();grow(k,u,false);for(size_t i=z0;i<k.h.size()&&!d;i++){if(mode==1)u+=1;int top=mode==2?1:n;for(int j=0;j<top&&!d;j++){int c=0;while(c<4&&k.h[i].s[c]==e.h[j].s[c])c++;if(mode==0||mode==2)u+=min(4,c+1);else if(c)u+=min(4,c+1);if(c<4)continue;if(two2&&!two(k,i,e,j,u))continue;d=test(k,i,e,j,u);}}}
   const char*nn[3]={"peelscan","peelidx","gapfull"};printf(" %s%d %lld",nn[mode],two2+1,d?u:-u);}
  // joins: mode 0 hash, same sets and growth; 1 found program + 2nd example; 2 found program, lazy E, 1 example; 3 lazy E + 2nd example; 4 found program on the chain; 5 chain + 2nd example; 6 hash lazy 2 examples
  const char*jn[7]={"hash1","join2","lazy1","lazy2","jchain1","jchain2","hashlazy2"};
  for(int mode=0;mode<7;mode++){bool ch=mode==4||mode==5,lz=mode==2||mode==3||mode==6,t2=mode==1||mode==3||mode==5||mode==6,ha=mode==0||mode==6;ll u=ch?2*P:0;Ls k,e;k.rd=false;e.rd=true;grow(k,u,false);if(ch)chain(e,u);else grow(e,u,false);bool d=false;set<pair<int,int>>tried;
   while(!d&&u<LIM&&(ch||(int)k.st.size()<=n||(int)e.st.size()<=n)){auto m=ha?runH(k,e,u):runJ(k,e,u);stable_sort(m.begin(),m.end(),[&](auto&a,auto&b){return k.h[a.first].n+e.h[a.second].n<k.h[b.first].n+e.h[b.second].n;});for(auto&x:m)if(!d&&tried.insert(x).second){if(t2&&!two(k,x.first,e,x.second,u))continue;d=test(k,x.first,e,x.second,u);}
    if(d)break;bool gk;if(ch){if((int)k.st.size()>n)break;gk=true;}else if(!lz)gk=k.h.size()<=e.h.size()&&(int)k.st.size()<=n;else{int c=e.st.size();double last=e.st[c-1]-e.st[c-2],prev=c>2?e.st[c-2]-e.st[c-3]:1;double nx=last*max(3.0,last/prev);gk=(int)k.st.size()<=n&&e.h.size()+nx>k.h.size();}
    if(gk)grow(k,u,false);else grow(e,u,false);}
   printf(" %s %lld",jn[mode],d?u:-u);}
  printf("\n");}
  fflush(stdout);}}'''
b=b.replace(end,new)
open('boot2x.cpp','w').write(a+'for(int arm=0;arm<4;arm++)'+b)
