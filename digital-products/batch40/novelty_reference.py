"""Independent fictional label-record geometry, no physical print/cut configuration."""
from fractions import Fraction
from math import floor,ceil

def strip(W,H,a,b,g):
    def count(span,size,g):
        return sum(1 for i in range(0,span+1,size+g) if i+size<=span)
    n,r=count(W,a,g),count(W,b,g)
    yn=n*min(6,count(H,b,g));yr=r*min(6,count(H,a,g))
    pairs=[(i,j) for i in range(7 if n else 1) for j in range(7 if r else 1)
           if i*b+j*a+max(0,i+j-1)*g<=H]
    i,j=min(pairs,key=lambda p:(-(p[0]*n+p[1]*r),p[0],-p[1]))
    return yn,yr,i,j,i*n+j*r

def circles(W,H,d,g,p,v,o):
    assert 0<=o<p and p>=d+g
    clearance=d+g
    assert min(o*o+v*v,(p-o)**2+v*v)>=clearance**2 and (2*v)**2>=clearance**2
    cols=lambda offset:sum(1 for x in range(offset,W+1,p) if x+d<=W)
    A=cols(0);B=cols(o)
    rows=[j for j in range(0,H+1,v) if j+d<=H]
    total=sum(cols(0 if k%2==0 else o) for k,_ in enumerate(rows))
    return A,B,len(rows),total

def scale(tx,ty,mx,my,t):
    X=Fraction(mx,tx);Y=Fraction(my,ty)
    d=abs(X-Y)
    denom=tx*ty
    cross=int(d*denom)
    assert d*denom==cross
    return floor(X*10000),floor(Y*10000),cross,denom,d<=Fraction(t,10000)

def union(W,H,A,B):
    for x0,y0,x1,y1 in [A,B]:
        assert 0<=x0<x1<=W and 0<=y0<y1<=H
    def size(z):return (z[2]-z[0])*(z[3]-z[1])
    iw=max(0,min(A[2],B[2])-max(A[0],B[0]))
    ih=max(0,min(A[3],B[3])-max(A[1],B[1]))
    # Independent elementary-cell decomposition of the canvas.
    X=sorted(set([0,W,A[0],A[2],B[0],B[2]]))
    Y=sorted(set([0,H,A[1],A[3],B[1],B[3]]))
    areas=[0,0,0]
    for xl,xr in zip(X,X[1:]):
        for yl,yr in zip(Y,Y[1:]):
            q=sum(z[0]<=xl and xr<=z[2] and z[1]<=yl and yr<=z[3] for z in [A,B])
            areas[q]+=(xr-xl)*(yr-yl)
    assert areas[2]==iw*ih and areas[1]+areas[2]==size(A)+size(B)-iw*ih
    return iw,ih,areas[2],areas[1]+areas[2],areas[0]

def anchor(W,H,A,B,t):
    sa,oa=A;sb,ob=B
    assert sa!=sb and oa!=ob
    assert all(0<=x<=W and 0<=y<=H for x,y in (sa,oa,sb,ob))
    dxA,dyA=(o-s for s,o in zip(sa,oa));dxB,dyB=(o-s for s,o in zip(sb,ob))
    # Equal translation discrepancy also equals change to anchor separation.
    drift=max(abs((ob[0]-oa[0])-(sb[0]-sa[0])),abs((ob[1]-oa[1])-(sb[1]-sa[1])))
    return dxA,dyA,dxB,dyB,drift,drift<=t

def turn(W,H,x,y,w,h):
    assert 0<=x<x+w<=W and 0<=y<y+h<=H
    P=[(H-v,u) for u,v in [(x,y),(x+w,y),(x,y+h),(x+w,y+h)]]
    a=min(q[0] for q in P);b=min(q[1] for q in P)
    return H,W,a,b,max(q[0] for q in P)-a,max(q[1] for q in P)-b

def verify():
    assert strip(100,100,60,35,0)==(2,2,1,1,3)
    assert strip(10,10,11,11,0)==(0,0,0,0,0)
    assert strip(100,100,10,10,0)==(60,60,4,6,100)
    assert strip(10,10,3,3,1)==(2*2,2*2,0,2,4)
    assert circles(100,100,20,0,20,18,10)==(5,4,5,23)
    assert circles(19,100,20,0,20,18,10)==(0,0,5,0)
    assert circles(20,20,20,0,20,20,0)==(1,1,1,1)
    for q in [(100,100,20,0,19,18,10),(100,100,20,0,20,16,10),(100,100,20,0,100,5,50)]:
        try:circles(*q)
        except AssertionError:pass
        else:raise AssertionError('invalid pitch permitted')
    assert scale(100,100,99,101,200)==(9900,10100,200,10000,True)
    assert scale(100,100,99,101,199)==(9900,10100,200,10000,False)
    assert scale(3,7,1,2,1000)==(3333,2857,1,21,True)
    assert scale(3,7,1,2,476)==(3333,2857,1,21,False) # rounded display difference 476 is insufficient proof
    assert union(100,100,(10,20,50,60),(30,40,70,80))==(20,20,400,2800,7200)
    assert union(100,100,(0,0,50,50),(50,0,100,50))==(0,50,0,5000,5000)
    assert union(100,100,(0,0,100,100),(25,25,75,75))==(50,50,2500,10000,0)
    assert anchor(100,100,((10,10),(15,13)),((80,50),(84,54)),1)==(5,3,4,4,1,True)
    assert anchor(100,100,((10,10),(15,13)),((80,50),(84,54)),0)==(5,3,4,4,1,False)
    assert anchor(100,100,((5,5),(0,0)),((50,50),(45,45)),0)==(-5,-5,-5,-5,0,True)
    assert turn(100,80,10,20,30,15)==(80,100,45,10,15,30)
    assert turn(100,80,0,65,30,15)==(80,100,0,0,15,30)
    print('Six independent fictional geometry mechanisms, 22 exact examples passed')
if __name__=='__main__':verify()
