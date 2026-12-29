"""Independent bounded synthetic stem record arithmetic; no actual floral decisions."""
from fractions import Fraction
from math import ceil

def loss(N,p):
    assert 0<=p<10000
    additive=ceil(Fraction(N*(10000+p),10000))
    gross=ceil(Fraction(N*10000,10000-p))
    return additive,gross,gross-additive

def cover(a,b,ca,cb,D):
    all_pairs=[(i,j) for i in range(ca+1) for j in range(cb+1) if a*i+b*j>=D]
    if not all_pairs:return None,None,None,None,False
    i,j=min(all_pairs,key=lambda p:(a*p[0]+b*p[1]-D,p[0]+p[1],p[0]))
    return i,j,a*i+b*j,a*i+b*j-D,True

def cycle(a,b,c,d):
    x=next(n for n in range(1,b+1) if n*a%b==0)
    y=next(n for n in range(1,d+1) if n*c%d==0)
    z=next(n for n in range(x,x*y+1,x) if n%y==0)
    return x,y,z,z*a//b,z*c//d

def ratio(N,P,A,r,s):
    assert P<=N
    k=0
    # independent bounded integer search via floor of exact fractional bounds
    k=int(min(Fraction(N-P,r),Fraction(A,s)))
    return k,k*r,k*s,N-P-k*r,A-k*s

def balanced(T,N,lo,hi):
    assert lo<=hi
    values=[(i*T)//N-((i-1)*T)//N for i in range(1,N+1)]
    smallest=min(values);highest=max(values)
    high=sum(v>smallest for v in values)
    assert len(set(values))<=2 and sum(values)==T
    return smallest,high,N-high,high,highest,smallest>=lo and highest<=hi

def flex(dA,dB,xA,xB,S):
    left_A=dA-min(dA,xA)
    left_B=dB-min(dB,xB)
    cover=min(S,left_A+left_B)
    return left_A,left_B,left_A+left_B-cover,S-cover,dA+dB-left_A-left_B+cover

def verify():
    assert loss(90,1000)==(99,100,1)
    assert loss(0,9999)==(0,0,0)
    assert loss(1,9999)==(2,10000,9998)
    assert loss(9,0)==(9,9,0)
    assert cover(8,11,3,3,29)==(1,2,30,1,True)
    assert cover(8,11,0,2,29)==(None,None,None,None,False)
    assert cover(8,11,0,0,0)==(0,0,0,0,True)
    assert cover(10,10,2,2,10)==(0,1,10,0,True)
    assert cover(5,10,2,2,10)==(0,1,10,0,True)
    assert cycle(6,10,4,12)==(5,3,15,9,5)
    assert cycle(10,10,12,12)==(1,1,1,1,1)
    assert cycle(1,997,1,991)==(997,991,988027,991,997)
    assert ratio(17,8,10,2,3)==(3,6,9,3,1)
    assert ratio(9,9,10,2,3)==(0,0,0,0,10)
    assert ratio(1,0,10,2,3)==(0,0,0,1,10)
    assert balanced(47,8,5,6)==(5,7,1,7,6,True)
    assert balanced(48,8,6,6)==(6,0,8,0,6,True)
    assert balanced(0,8,0,0)==(0,0,8,0,0,True)
    assert balanced(47,8,5,5)==(5,7,1,7,6,False)
    assert flex(10,9,7,3,5)==(3,6,4,0,15)
    assert flex(10,9,20,3,5)==(0,6,1,0,18)
    assert flex(0,0,4,2,7)==(0,0,0,7,0)
    print('Six independent synthetic mechanisms, 22 exact examples passed')
if __name__=='__main__':verify()
