"""Independent synthetic sprite metadata arithmetic, no image or render access."""
from itertools import product
def grid(W,H,w,h,L,R,T,B,gx,gy,i):
    xs=list(range(L,W-R-w+1,w+gx));ys=list(range(T,H-B-h+1,h+gy))
    assert xs and ys and 0<=i<len(xs)*len(ys)
    coords=list(product(enumerate(ys),enumerate(xs)))
    (r,y),(c,x)=coords[i]
    return len(xs),len(ys),len(coords),r,c,x,y
def pivot(W,H,w,h,tx,ty,sx,sy):
    assert 0<=tx and 0<=ty and tx+w<=W and ty+h<=H and 0<=sx<W and 0<=sy<H
    return sx-tx,sy-ty
def rotate(w,h,u,v,x,y):
    assert 0<=u<w and 0<=v<h
    rows=[[(j,i) for j in range(w)] for i in range(h)]
    rotated=list(zip(*rows[::-1]))
    for r,row in enumerate(rotated):
        for c,uv in enumerate(row):
            if uv==(u,v):return h,w,x+c,y+r
    raise AssertionError()
def bounds_overlap(W,H,a,b):
    def cells(r):
        x,y,w,h,p=r
        return set(product(range(x-p,x+w+p),range(y-p,y+h+p)))
    ac,bc=cells(a),cells(b)
    return all(0<=x<W and 0<=y<H for x,y in ac),all(0<=x<W and 0<=y<H for x,y in bc),len(ac&bc)
def nine(w,h,tw,th,L,R,T,B):
    return w-L-R,h-T-B,tw-L-R,th-T-B
def ping(aliases,durations):
    ordered=list(aliases)+list(reversed(aliases[1:-1]))
    lookup=dict(zip(aliases,durations))
    return ordered,len(ordered),sum(lookup[a] for a in ordered)
def verify():
    assert grid(70,54,16,12,2,3,1,2,1,2,5)==(3,3,9,1,2,36,15)
    assert pivot(32,40,20,24,6,8,16,35)==(10,27)
    assert pivot(32,40,20,24,6,8,1,2)==(-5,-6)
    assert rotate(5,3,1,2,10,20)==(3,5,10,21)
    assert bounds_overlap(64,32,(2,2,16,12,2),(22,2,16,12,2))==(True,True,0)
    assert bounds_overlap(64,32,(2,2,16,12,2),(21,2,16,12,2))==(True,True,16)
    assert nine(32,24,50,30,5,7,4,6)==(20,14,38,20)
    assert nine(32,24,12,30,5,7,4,6)==(20,14,0,20)
    assert ping(['A','B','C'],[80,120,150])==(['A','B','C','B'],4,470)
    print('six independent synthetic geometry and duration mechanisms verified')
if __name__=='__main__':verify()
