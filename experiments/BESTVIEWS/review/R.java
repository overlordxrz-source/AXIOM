import java.util.*; import java.util.stream.*; import java.nio.file.*;
public class R {
  static int n,N,FULL; static int[][] V; static int[] vb; static int[][] pos; static int[][] M; static int[] H;
  static int par(int x){return Integer.bitCount(x)&1;}
  static void rec(int[] b,int k,int last,boolean[] span,List<int[]> out){ if(k==n){out.add(b.clone());return;}
    for(int v=last+1;v<N;v++) if(!span[v]){ boolean[] s=span.clone(); for(int x=0;x<N;x++) if(span[x]) s[x^v]=true; b[k]=v; rec(b,k+1,v,s,out);} }
  static int map(int B,int[] p){int r=0; while(B!=0){int x=Integer.numberOfTrailingZeros(B); r|=1<<p[x]; B&=B-1;} return r;}
  // price in plain view by memo on world sets
  static int cost(int S,int g,HashMap<Integer,Integer> memo,int[] qs){ int a=S&g; if(a==0||a==S) return 0; Integer c=memo.get(S); if(c!=null) return c; int best=1<<20;
    for(int q:qs){int x=S&H[q],y=S&~H[q]; if(x!=0&&y!=0) best=Math.min(best,cost(x,g,memo,qs)+cost(y,g,memo,qs));} best+=Integer.bitCount(S); memo.put(S,best); return best;}
  static List<int[]> trees(int S,int g,HashMap<Integer,Integer> memo,int[] qs,HashMap<Integer,List<int[]>> tm){ int a=S&g; if(a==0||a==S) return List.of(new int[]{S});
    List<int[]> r=tm.get(S); if(r!=null) return r; r=new ArrayList<>(); HashSet<Integer> seen=new HashSet<>();
    for(int q:qs){int x=S&H[q],y=S&~H[q]; if(x!=0&&y!=0&&cost(x,g,memo,qs)+cost(y,g,memo,qs)+Integer.bitCount(S)==cost(S,g,memo,qs)){
      for(int[] l:trees(x,g,memo,qs,tm)) for(int[] m:trees(y,g,memo,qs,tm)){ int[] t=new int[l.length+m.length+1]; t[0]=S; System.arraycopy(l,0,t,1,l.length); System.arraycopy(m,0,t,1+l.length,m.length); r.add(t); if(r.size()>300000) throw new RuntimeException("many"); } } }
    tm.put(S,r); return r;}
  record Key(int look,String s){}
  static String str(int[] t){int[] c=t.clone(); Arrays.sort(c); StringBuilder b=new StringBuilder(); for(int x:c){b.append((char)(x>>>16)); b.append((char)x);} return b.toString();}
  static int find(int[] u,int i){while(u[i]!=i){u[i]=u[u[i]]; i=u[i];} return i;}
  static int[] level(int f,int[] price,int c,int[] tab,long[] sym){ // returns N,D,W,K(ways),star,clique,cover,maxTreesOfLook
    HashMap<Integer,int[]> look=new HashMap<>(); List<Integer> reps=new ArrayList<>(); int cnt=0; int[] nl=new int[100000];
    for(int i=0;i<V.length;i++) if(price[i]==c){ cnt++; int[] e=look.get(tab[i]); if(e==null){ int id=reps.size(); reps.add(tab[i]);
        for(int m=0;m<M.length;m++){ int h=0; for(int y=0;y<N;y++) if((tab[i]>>>M[m][y]&1)!=0) h|=1<<y; look.putIfAbsent(h,new int[]{id,m}); look.putIfAbsent(~h&FULL,new int[]{id,m}); } e=look.get(tab[i]); } nl[e[0]]++; }
    int D=reps.size(); int[] unit=new int[n]; for(int i=0;i<n;i++) unit[i]=1<<i;
    HashMap<Key,Integer> id=new HashMap<>(); List<int[]> T=new ArrayList<>(); List<Integer> TL=new ArrayList<>(); int[] first=new int[D+1]; int most=0;
    for(int i=0;i<D;i++){ first[i]=T.size(); int g=reps.get(i); for(int[] t:trees(FULL,g,new HashMap<>(),unit,new HashMap<>())){ Key k=new Key(i,str(t)); if(id.putIfAbsent(k,T.size())==null){T.add(t);TL.add(i);} } most=Math.max(most,T.size()-first[i]); }
    first[D]=T.size(); int[] up=new int[T.size()]; for(int i=0;i<up.length;i++) up[i]=i;
    for(int i=0;i<D;i++){ int g=reps.get(i); long aut=0; List<int[]> A=new ArrayList<>();
      for(int[] m:M){ int h=map(g,m); if(h==g||h==(~g&FULL)){aut++; A.add(m);} }
      long s=aut*nl[i]; if(sym[0]==0) sym[0]=s; else if(sym[0]!=s) System.out.println("SYMMETRY COUNT DIFFERS f="+f+" "+sym[0]+" "+s);
      int[] tv=new int[V.length]; Arrays.fill(tv,-1); int[] tt=new int[V.length];
      for(int a=first[i];a<first[i+1];a++){ int[] t=T.get(a);
        for(int[] m:A){ int[] z=new int[t.length]; for(int k=0;k<z.length;k++) z[k]=map(t[k],m); up[find(up,a)]=find(up,id.get(new Key(i,str(z)))); }
        HashSet<Integer> bl=new HashSet<>(); for(int x:t) bl.add(x); List<Integer> q=new ArrayList<>();
        for(int S:t) if((S&g)!=0&&(S&g)!=S){ int m=0; for(int v=1;v<N;v++){int x=S&H[v],y=S&~H[v]; if(x!=0&&y!=0&&bl.contains(x)&&bl.contains(y)) m|=1<<v;} q.add(m);} 
        int[] qq=q.stream().mapToInt(x->x).toArray();
        next: for(int v=0;v<V.length;v++){ for(int m:qq) if((vb[v]&m)==0) continue next;
          if(tv[v]<0){tv[v]=1; tt[v]=map(g,pos[v]);}
          int[] e=look.get(tt[v]); if(e==null){ continue; } // possible only above the best level
          int[] p=M[e[1]]; int[] z=new int[t.length]; for(int k=0;k<z.length;k++) z[k]=map(map(t[k],pos[v]),p); up[find(up,a)]=find(up,id.get(new Key(e[0],str(z)))); } } }
    HashMap<Integer,BitSet> cl=new HashMap<>(); for(int a=0;a<up.length;a++) cl.computeIfAbsent(find(up,a),x->new BitSet()).set(TL.get(a));
    int K=cl.size(),star=0; int[] w=new int[D]; for(int i=0;i<D;i++) w[i]=i; BitSet[] nb=new BitSet[D]; for(int i=0;i<D;i++) nb[i]=new BitSet();
    for(BitSet b:cl.values()){ if(b.cardinality()==D) star++; int s=b.nextSetBit(0); for(int i=s;i>=0;i=b.nextSetBit(i+1)){w[find(w,i)]=find(w,s); nb[i].or(b);} }
    int W=0,clique=1; for(int i=0;i<D;i++){ if(find(w,i)==i) W++; if(nb[i].cardinality()<D) clique=0; }
    List<BitSet> sets=new ArrayList<>(new HashSet<>(cl.values())); int cover=0; BitSet left=new BitSet(); left.set(0,D); while(!left.isEmpty()){ BitSet bb=null; int bc=-1; for(BitSet b:sets){BitSet x=(BitSet)b.clone(); x.and(left); if(x.cardinality()>bc){bc=x.cardinality();bb=b;}} left.andNot(bb); cover++; }
    // largest distance between two looks in one group
    int dia=0; for(int i=0;i<D;i++){ BitSet seen=new BitSet(); seen.set(i); BitSet fr=(BitSet)seen.clone(); int d=0; while(true){ BitSet nx=new BitSet(); for(int j=fr.nextSetBit(0);j>=0;j=fr.nextSetBit(j+1)) nx.or(nb[j]); nx.andNot(seen); if(nx.isEmpty()) break; d++; seen.or(nx); fr=nx;} dia=Math.max(dia,d);} 
    return new int[]{cnt,D,W,K,star,clique,cover,dia,most}; }
  public static void main(String[] a) throws Exception{ n=Integer.parseInt(a[0]); N=1<<n; FULL=n==5?-1:(1<<N)-1; H=new int[N]; for(int v=0;v<N;v++) for(int x=0;x<N;x++) if(par(x&v)==1) H[v]|=1<<x;
    List<int[]> L=new ArrayList<>(); boolean[] s0=new boolean[N]; s0[0]=true; rec(new int[n],0,0,s0,L); V=L.toArray(new int[0][]); vb=new int[V.length]; pos=new int[V.length][N];
    for(int i=0;i<V.length;i++) for(int k=0;k<n;k++){ vb[i]|=1<<V[i][k]; for(int x=0;x<N;x++) pos[i][x]|=par(x&V[i][k])<<k; }
    List<int[]> ps=new ArrayList<>(); perm(new int[n],0,0,ps); M=new int[ps.size()*N][N]; int c=0; for(int[] p:ps) for(int s=0;s<N;s++){ for(int x=0;x<N;x++){int y=s; for(int i=0;i<n;i++) if((x>>i&1)!=0) y^=1<<p[i]; M[c][x]=y;} c++; }
    long agl=N; for(int i=0;i<n;i++) agl*=(N-(1<<i)); final long AGL=agl; System.out.println("views "+V.length+" AGL "+AGL);
    List<String> K=Files.readAllLines(Path.of("kinds_"+n+".txt")); int[] all=IntStream.range(1,N).toArray(); long[] tot=new long[1];
    // subcubes smallest first
    K.parallelStream().map(line->{ String[] q=line.split(" "); int f=(int)Long.parseLong(q[0]); int[] price=new int[V.length],tab=new int[V.length]; HashMap<Integer,Integer> pc=new HashMap<>(); int[] unit=new int[n]; for(int i=0;i<n;i++) unit[i]=1<<i;
      TreeSet<Integer> lv=new TreeSet<>(); for(int i=0;i<V.length;i++){ int g=map(f,pos[i]); tab[i]=g; price[i]=pc.computeIfAbsent(g,z->0); if(price[i]==0){price[i]=cost(FULL,g,new HashMap<>(),unit); pc.put(g,price[i]);} lv.add(price[i]); }
      int fl=cost(FULL,f,new HashMap<>(),all); long[] sy=new long[1]; int m=lv.first(); int[] r=level(f,price,m,tab,sy); synchronized(tot){tot[0]+=2*AGL/sy[0];}
      String ok=(m==Integer.parseInt(q[1])&&r[0]==Integer.parseInt(q[2])&&r[1]==Integer.parseInt(q[3])&&fl==Integer.parseInt(q[4])&&r[2]==Integer.parseInt(q[5]))?"OK":"DIFF";
      String second="-"; Integer m2=lv.higher(m); if(m2!=null){ try{ long[] s2=new long[1]; second=m2+" "+Arrays.toString(level(f,price,m2,tab,s2)).replaceAll("[\\[\\],]",""); }catch(RuntimeException e){second="ERR "+e;} }
      return ok+" | "+q[0]+" "+q[6]+" "+q[7]+" | "+m+" "+fl+" "+Arrays.toString(r).replaceAll("[\\[\\],]","")+" | "+second; }).forEachOrdered(System.out::println);
    System.out.println("orbit sum + 2 constants = "+(tot[0]+2)+" ; 2^(2^n) = "+(1L<<N)); }
  static void perm(int[] p,int k,int used,List<int[]> out){ if(k==n){out.add(p.clone());return;} for(int i=0;i<n;i++) if((used>>i&1)==0){p[k]=i; perm(p,k+1,used|1<<i,out);} }
}
