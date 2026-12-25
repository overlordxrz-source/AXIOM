"""More tables: which present requirement can be carried by which loops; mean chance against tries.  python3 -B t18.py"""
import sys,random,itertools as it
sys.dont_write_bytecode=True
import tables as T
s1=lambda a,b:{(min(a,b),max(a,b))}; C=167
T.tab('T16 10 pairs serve 1,000 loops, 10 further loops',C,[s1(2*i,2*i+1) for i in range(10) for _ in range(100)]+[s1(2*i,2*i+1) for i in range(10,20)],1000)
# near copies: 25 partners that are 25 slightly different versions of one running value, every loop accepting only its own version, and two hubs, also in 25 versions
T.tab('T18 near copies: loop i needs version i of A and version i of B',C,[s1(i,30+i) for i in range(25) for _ in range(10)],1000)
