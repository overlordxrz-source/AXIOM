# makes a copy of the first program that writes its long pieces (P), further pieces behind (B) and in front (F) and its growth lists (G) to a file and STOPS before any loop is built.
# usage: python3 -B lists_dump.py PAIRS_CPP WORKDIR   (then WORKDIR/dump dev gen > lists_dev.txt; WORKDIR/dump wide gen > lists_wide.txt)
import sys,subprocess
s=open(sys.argv[1]).read(); a=" // companions: exact set of reachable values"; assert s.count(a)==1
stop=' {auto wr=[&](char k,const vector<int8_t>&w){putchar(k);for(auto z:w)printf(" %d",(int)f.A[z]);puts("");};for(int i=0;i<N;i++)wr(\'P\',W[i]);for(int e=0;e<XL;e++)wr(e<XR?\'B\':\'F\',EX[e]);for(auto&w:P)wr(\'G\',w);return 0;}\n'
open(sys.argv[2]+'/dump.cpp','w').write(s.replace(a,stop+a)); subprocess.check_call(['c++','-O2','-std=c++17','-w','-o',sys.argv[2]+'/dump',sys.argv[2]+'/dump.cpp'])
