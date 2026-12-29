"""Independent rational timecode arithmetic, symbolic metadata only; no media operations."""
from fractions import Fraction
from math import floor,ceil
def half(v):
    assert v>=0
    return floor(Fraction(v)+Fraction(1,2))
def drop(h,m,s,f):
    assert 0<=h<=23 and 0<=m<=59 and 0<=s<=59 and 0<=f<=29
    assert not (s==0 and m%10 and f<2)
    n=(3600*h+60*m+s)*30+f
    # Count skipped numeric labels at each earlier/current minute boundary,
    # instead of closed-form formula.
    skip=sum(2 for i in range(1,h*60+m+1) if i%10)
    return n,skip,n-skip
def rollover(a,b,wrap):
    day=86400*24
    assert 0<=a<day and 0<=b<day and type(wrap)==bool and wrap==(b<a)
    n=b+(day if wrap else 0)
    return n,n-a,n-a+1
def rounding(F,sn,sd,dn,dd):
    assert len(F)==3 and all(0<=n<=1000000 for n in F) and min(sn,sd,dn,dd)>0
    ratio=Fraction(dn,dd)/Fraction(sn,sd)
    individual=tuple(half(n*ratio) for n in F)
    summed=sum(individual);aggregate=half(sum(F)*ratio)
    return individual,summed,aggregate,summed-aggregate
def preserve(F,sn,sd,dn,dd):
    assert 0<=F<=1000000 and min(sn,sd,dn,dd)>0
    s=Fraction(F*sd,sn);d=Fraction(F*dd,dn)
    src=half(1000*s);unchanged=half(1000*d)
    return half(s*Fraction(dn,dd)),src,unchanged,unchanged-src
def ndf(F,r):
    assert 0<=F<=1000000 and r in (24,30,60)
    nom=half(Fraction(F*1000,r))
    actual=half(Fraction(F*1000,1)/Fraction(r*1000,1001))
    return nom,actual,actual-nom
def sample(F,N,D,S):
    assert 0<=F<=1000000 and min(N,D,S)>0
    n=F*D*S;v=Fraction(n,N);q=floor(v)
    return N,q,n-q*N,ceil(v),half(v)
def verify():
    assert drop(0,10,0,0)==(18000,18,17982)
    assert drop(0,1,0,2)==(1802,2,1800)
    assert drop(1,0,0,0)==(108000,108,107892)
    assert drop(0,0,0,0)==(0,0,0)
    assert rollover(2073599,1,True)==(2073601,2,3)
    assert rollover(1,1,False)==(1,0,1)
    assert rollover(0,2073599,False)==(2073599,2073599,2073600)
    assert rounding([2,2,2],24,1,30,1)==((3,3,3),9,8,1)
    assert rounding([1,1,1],30,1,24,1)==((1,1,1),3,2,1)
    assert rounding([0,0,0],24000,1001,25,1)==((0,0,0),0,0,0)
    assert preserve(24000,24000,1001,25,1)==(25025,1001000,960000,-41000)
    assert preserve(24000,24000,1001,30,1)==(30030,1001000,800000,-201000)
    assert preserve(24,24,1,24,1)==(24,1000,1000,0)
    assert ndf(108000,30)==(3600000,3603600,3600)
    assert ndf(216000,60)==(3600000,3603600,3600)
    assert ndf(0,24)==(0,0,0)
    assert sample(3,30000,1001,48000)==(30000,4804,24000,4805,4805)
    assert sample(5,30000,1001,48000)==(30000,8008,0,8008,8008)
    assert sample(1,2,1,1)==(2,0,1,1,1)
    for fn,args in [(drop,(0,1,0,0)),(rollover,(2073599,1,False)),(rounding,([2,2,2],24,0,30,1)),(preserve,(24000,24000,1001,30,0)),(ndf,(108000,25)),(sample,(3,0,1001,48000))]:
        try:fn(*args)
        except AssertionError:pass
        else:raise AssertionError((fn,args))
    print('19 exact symbolic frame arithmetic examples, six invalid gates passed')
if __name__=='__main__':verify()
