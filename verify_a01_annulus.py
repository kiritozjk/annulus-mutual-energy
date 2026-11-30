"""Independent floating-point sanity checks, not proof. Standard library only."""
import math, random
from math import exp, expm1, cos, pi

def g(x,y,L,a,K=2000):
    return x*(L-y)/L+math.fsum(exp(-k*(y-x))*(-expm1(-2*k*x))*(-expm1(-2*k*(L-y)))/(k*(-expm1(-2*k*L)))*cos(k*a) for k in range(1,K+1))

def E(x,y,L,A,B):
    return math.fsum(g(x,y,L,a-b,300) for a in A for b in B)

if __name__ == "__main__":
    r=random.Random(361); checks=0; min_gap=float('inf')
    for x,y,L in [(.3,.8,1.2),(.2,1.7,2.5),(1.0,1.3,3.0)]:
        for n in range(2,9):
            R=[2*pi*j/n for j in range(n)]; er=E(x,y,L,R,R)
            assert abs(er-n*g(n*x,n*y,n*L,0,300))<1e-10
            for _ in range(15):
                A=[r.uniform(0,2*pi) for j in R]; gap=E(x,y,L,A,A)-er
                assert gap>=-1e-10
                min_gap=min(gap,min_gap); checks+=1
            A=[(j-(n-1)/2)*.001 for j in range(n)]; B=[a+pi for a in A]
            stagger=[a+pi/n for a in R]
            assert E(x,y,L,A,B)<E(x,y,L,R,stagger)
            assert E(x,y,L,A,B)>n*n*g(x,y,L,pi,300)
    print('random configurations',checks,'minimum observed positive gap',min_gap,'cover identities',21,'cluster inequalities',21)
    x,y,L=.3,.8,1.2; R=[0,pi]; S=[pi/2,3*pi/2]; A=[-pi/8,pi/8]; B=[pi-pi/8,pi+pi/8]
    print('n=2 stagger',E(x,y,L,R,S),'cluster',E(x,y,L,A,B),'infimum',4*g(x,y,L,pi))
