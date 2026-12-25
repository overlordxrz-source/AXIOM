# writes copies of guard.cpp (refuses to label the wide family) with one fault each
import sys,subprocess
S='/private/tmp/claude-501/s/723110316957/scratchpad/c2/'
src=open('guard.cpp').read()
F={
'F1_new_helper':[('LL z=ev<LL>(p.e,L,NO);if(p.h>=0){LL M[6]={h,x,0,1,NO,0};h=ev<LL>(p.he,M,NO);}a=z;','if(p.h>=0){LL M[6]={h,x,0,1,NO,0};h=ev<LL>(p.he,M,NO);L[5]=h;}a=ev<LL>(p.e,L,NO);')],
'F2_no_growth_label':[('if(!grows(Q[i])&&onAll','if(onAll')],
'F3_long_only_behind':[('for(int e=1;e<=XL;e++)for(int z=0;z<m;z++)','for(int e=1;e<=XR;e++)for(int z=0;z<m;z++)')],
'F4_prune_without_asking':[('if(p[o.first]==p[o.second]){pull','{pull')],
'F5_own_values_ignored':[('for(int e=0;e<X;e++)for(int z=0;z<m;z++)if(Z[z]','for(int e=0;e<X;e++)for(int z=0;z<1;z++)if(Z[z]'),('for(int e=1;e<=XL;e++)for(int z=0;z<m;z++)','for(int e=1;e<=XL;e++)for(int z=0;z<1;z++)')],
# companions that have a conflict of their own are dropped from the single search although the answer separates it
'F6_singles_lost':[("if(q.one.size()){q.label=1;","for(size_t i=0;i<q.one.size();)if(own[q.one[i]].size())q.one.erase(q.one.begin()+i);else i++;if(q.one.size()){q.label=1;")],
'F7_pairs_not_on_long':[('for(int s=0;s<2&&ok;s++){lg=s;if(conflict','for(int s=0;s<1&&ok;s++){lg=s;if(conflict')],
'F8_short_only_behind':[('for(int e=0;e<X;e++)for(int z=0;z<m;z++)if(Z[z]','for(int e=0;e<KM;e++)for(int z=0;z<m;z++)if(Z[z]')],
'F9_wrong_owner':[('int t=z==1?a:b;','int t=z==1?b:a;')],
'F10_answer_names_from_wrong_loop':[('for(size_t i=part;i<Q.size();i+=parts){','for(size_t i=part;i<Q.size();i+=parts){size_t i0=i;(void)i0;'),('Id p=names(b,U0),pl=names(bl);q=judge(p,pl,false);}\n','Id p=names(b,U0),pl=names(bl);q=judge(p,p.size()?pl:pl,false);if(q.label==2&&q.two.size()==1)q.label=3;}\n')],
}
for n,ch in F.items():
    s=src
    for a,b in ch:
        assert s.count(a)==1,(n,a,s.count(a)); s=s.replace(a,b)
    open(S+n+'.cpp','w').write(s); print(n,subprocess.run(['c++','-O3','-march=native','-std=c++17',S+n+'.cpp','-o',S+n],capture_output=True,text=True).stderr[:300])
