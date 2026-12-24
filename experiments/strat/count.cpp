// How many strategies are there up to a given size? ./count
#include "strat.cpp"
int main(){Lib K=lib(7,false),E=lib(7,true);auto n=[](const Lib&l,int k){return k<1||k+1>=(int)l.st.size()?0ll:(ll)l.st[k+1]-l.st[k];};for(int k=1;k<=7;k++)printf("words %d: formulas without memory %lld, with memory %lld\n",k,n(K,k),n(E,k));
 // c uses one variable only: 2 leaves -> 1, so formulas(k)/2^leaves; counted by enumeration
 auto cn=[&](int k){ll c=0;for(int i=K.st[k];i<K.st[k+1];i++)c+=!uses(K,i,1);return c;};ll tot=0;for(int s=2;s<=11;s++){ll a=0,b=0;for(int c=1;c<=min(6,s-1);c++){if(s-c<=7)a+=cn(c)*n(K,s-c);for(int e=1;e<=7;e++)for(int k1=1;k1<=7;k1++){int k2=s-c-e-k1;if(k2>=1&&k2<=7)b+=2*cn(c)*(n(E,e)-n(K,e))*n(K,k1)*n(K,k2);}}tot+=a+b;printf("size %d: %lld without M, %lld with M, together so far %lld\n",s,a,b,tot);}}
