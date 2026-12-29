"""Independent fictional quilt arithmetic; not manufacturing/cutting advice."""
from itertools import product
def parity(r,c,first):
    a=b=0
    for i,j in product(range(r),range(c)):
        if (i+j)%2==(0 if first=='A' else 1): a+=1
        else: b+=1
    return a,b
def sashing(r,c):
    cells=set(product(range(r),range(c)))
    h=sum((i+1,j) in cells for i,j in cells)
    v=sum((i,j+1) in cells for i,j in cells)
    cross=sum(all(p in cells for p in ((i+1,j),(i,j+1),(i+1,j+1))) for i,j in cells)
    return h,v,cross
def border(w,h,tiers):
    xmin=ymin=0;xmax=w;ymax=h
    out=[]
    for l,r,t,b in tiers:
        xmin-=l;xmax+=r;ymin-=t;ymax+=b
        out.append((xmax-xmin,ymax-ymin))
    return out
def backing(widths,heights,overlaps):
    positions=[0,widths[0]-overlaps[0],widths[0]-overlaps[0]+widths[1]-overlaps[1]]
    return max(s+x for s,x in zip(positions,widths)),min(heights)
def binding(w,h,n,length,overlap):
    net=length
    for _ in range(n-1):net+=length-overlap
    loop=net-overlap;perim=sum([w,h,w,h])
    return loop,net,perim,loop-perim
def precut(stocks,req):
    leftovers=stocks[:];n=0
    while all(a>=b for a,b in zip(leftovers,req)):
        leftovers=[a-b for a,b in zip(leftovers,req)];n+=1
    return [a//b for a,b in zip(stocks,req)],n,leftovers
def verify():
    assert parity(3,5,'B')==(7,8)
    assert parity(1,1,'A')==(1,0)
    assert sashing(3,4)==(8,9,6)
    assert sashing(1,4)==(0,3,0)
    assert border(1000,800,[(10,20,30,40),(5,15,25,35)])==[(1030,870),(1050,930)]
    assert backing([500,400,300],[900,920,910],[20,30])==(1150,900)
    assert binding(300,200,5,215,15)==(1000,1015,1000,0)
    assert binding(300,200,5,214,15)==(995,1010,1000,-5)
    assert precut([11,9,17],[2,3,4])==([5,3,4],3,[5,0,5])
    assert precut([0,9,17],[2,3,4])==([0,3,4],0,[0,9,17])
    print('six independent arithmetic mechanisms verified')
if __name__=='__main__':verify()
