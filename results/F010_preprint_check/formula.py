from fractions import Fraction as F
U=lambda m:(1-F(1,2**m))/(6-4*F(1,2**m)); Us=lambda m:(1-F(1,2**m))/8; s=lambda m:2**m//3
def H(n,K,V): return F(0) if K==n else 1/(F(2**K)/V(n-K)+s(K)/V(1))
def N(n,K,V=U): return V(n-K)/2**K
def B(n,K): return 1/(F(2**K)/U(n-K)+F(2**(K-2))/U(1))
if __name__=="__main__":
    for n,K in [(2,1),(3,1),(3,2),(4,2),(4,3),(5,3),(5,4),(6,4)]:
        print((n,K),"A",H(n,K,U),float(H(n,K,U)),"A*",H(n,K,Us),float(H(n,K,Us)))
    print("table"); 
    for n,K in [(3,2),(4,2),(5,4),(6,4)]: print(n,K,N(n,K),B(n,K),H(n,K,U),H(n,K,Us))
    print("B = 2^-(K-2) A(m+2,2):",all(B(n,K)==H(n-K+2,2,U)/2**(K-2) for n in range(3,30) for K in range(2,n)))
    print("s_K = alternating sum:",all(s(K)==sum(2**(i-1) for i in range(K-1,0,-2)) for K in range(0,60)))
    lo=min((H(n,K,U)/N(n,K),n,K) for n in range(3,60) for K in range(2,n)); print("min A/N",float(lo[0]),lo[1:],9/13, all(H(n,K,U)/N(n,K)>F(9,13) for n in range(3,60) for K in range(2,n)))
    print("A/B in (12/13,1]:",all(F(12,13)<H(n,K,U)/B(n,K)<=1 for n in range(3,60) for K in range(2,n)),"eq only K=2,3:",all((H(n,K,U)==B(n,K))==(K in(2,3)) for n in range(3,60) for K in range(2,n)))
    n,K=120,60; print("limits A/N,A/B,B/N,A*/A",*(float(x) for x in (H(n,K,U)/N(n,K),H(n,K,U)/B(n,K),B(n,K)/N(n,K),H(n,K,Us)/H(n,K,U))),9/13,12/13,.75,13/20)
    print("A(n,n-1):",all(H(n,n-1,U)==F(1,8*(2**(n-1)+s(n-1))) for n in range(1,40)))
    print("r<D both:",all(V(n-K-1)/2**(K+1)<H(n,K,V) for V in(U,Us) for n in range(2,60) for K in range(1,n)), "V(m)<2V(1):",all(V(m)<2*V(1) for V in(U,Us) for m in range(1,60)))
    print("K=1: A=N",all(H(n,1,U)==N(n,1) for n in range(2,40)))
    print("A* / N* range K>=2 (random slot):",float(min(H(n,K,Us)/N(n,K,Us) for n in range(3,60) for K in range(2,n))))
    D=H(6,4,U); print("Ex3.1",D,[D*8,D*32,D*16/U(2)],U(1)/2**5)
