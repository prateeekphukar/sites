"""Independent bounded synthetic parcel-record arithmetic; no real carrier rules."""
from math import prod
from itertools import permutations

def axis_grid(d, step):
    q=tuple(next(i for i in range(step,11001,step) if i>=x) for x in d)
    raw=prod(d);quant=prod(q)
    return raw,quant,quant-raw

def piece_group(a,b):
    one=sum(sorted(a)[-1:] + sorted(b)[-1:])
    group=max(sum((a[0],b[0])),sum((a[1],b[1])))
    return one, group, one-group

def length_girth(d):
    longest,mid,short=sorted(d,reverse=True)
    perimeter=sum([mid,short,mid,short])
    return longest, perimeter, longest+perimeter

def volume_bounds(lo,hi,t):
    assert all(l<=h for l,h in zip(lo,hi))
    lower=prod(lo); upper=prod(hi)
    if t>upper: state='BELOW'
    elif t<=lower: state='AT_OR_ABOVE'
    else: state='STRADDLES'
    return lower,upper,state

def gross_aggregate(p1,p2,c1,c2):
    parents=[p1,p2]
    children=[sum(c1),sum(c2)]
    assert all(p>=c for p,c in zip(parents,children))
    outer=sum(parents); extra=sum(children)
    return parents[0]-children[0],parents[1]-children[1],outer,outer+extra,extra

def snapshot(a,b,tol):
    # Choose a pairing that minimizes maximum distance, then rank deltas
    dist=lambda p:max(abs(i-j) for i,j in zip(a,p))
    minimax=min(dist(p) for p in permutations(b))
    aa=sorted(a); bb=sorted(b)
    deltas=tuple(abs(x-y) for x,y in zip(aa,bb))
    assert max(deltas)==minimax
    return (*deltas,minimax,minimax<=tol)

def verify():
    assert axis_grid((101,203,299),10)==(6130397,6930000,799603)
    assert axis_grid((10,20,30),10)==(6000,6000,0)
    assert piece_group([8,3],[2,9])==(17,12,5)
    assert piece_group([0,0],[0,0])==(0,0,0)
    assert length_girth([210,100,300])==(300,620,920)
    assert length_girth([120,120,100])==(120,440,560)
    assert volume_bounds([99,199,299],[101,201,301],6000000)==(5890599,6110601,'STRADDLES')
    assert volume_bounds([1,2,3],[1,2,3],6)==(6,6,'AT_OR_ABOVE')
    assert volume_bounds([1,2,3],[1,2,3],7)==(6,6,'BELOW')
    assert gross_aggregate(1000,800,[300,400],[200,300])==(300,300,1800,3000,1200)
    assert gross_aggregate(1000,500,[600,400],[200,300])==(0,0,1500,3000,1500)
    try:gross_aggregate(10,10,[6,5],[5,5])
    except AssertionError:pass
    else:raise AssertionError('negative residual allowed')
    assert snapshot([100,200,300],[302,199,101],2)==(1,1,2,2,True)
    assert snapshot([100,200,300],[302,199,101],1)==(1,1,2,2,False)
    print('Six independent synthetic parcel formulas verified with 14 boundary examples')
if __name__=='__main__':verify()
