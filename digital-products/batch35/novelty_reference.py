"""Independent rational arithmetic for supplied fictional bread records. No food preparation advice."""
from fractions import Fraction as Q
def exact(x):
    assert x.denominator==1
    return x.numerator
def sub(starter,h1,h2,water):
    old_f=exact(Q(starter*10000,10000+h1));old_w=starter-old_f
    new_w=exact(Q(old_f*h2,10000));new_s=old_f+new_w
    fresh=water+old_w-new_w
    return old_f,old_w,new_w,new_s,fresh
def basis(f,w,sf,sw,salt):
    tf=f+sf;tw=w+sw
    return tf,tw,int(Q(tw*10000,tf)),int(Q(salt*10000,tf)),int(Q(w*10000,f)) if f else None,int(Q(salt*10000,f)) if f else None
def inverse(m,h,s,x):
    f=Q(m,1+Q(h,10000)+Q(s,10000)+Q(x,10000))
    return tuple(exact(y) for y in (f,f*Q(h,10000),f*Q(s,10000),f*Q(x,10000)))
def residual(t,abp,sa,sb):
    a=exact(Q(t*abp,10000));b=t-a
    return a,b,a-sa,b-sb,t-sa-sb
def ledger(f,w,events):
    out=[]
    for rf,rw,af,aw in events:
        assert rf<=f and rw<=w
        f=f-rf+af;w=w-rw+aw;out.append((f,w))
    return out
def ratio(t,a,b,c,u,r):
    d=a+b+c
    return tuple(exact(Q(t*p,d)) for p in (a,b,c))+(t-u-r,)
def verify():
    assert sub(170,7000,10000,300)==(100,70,100,200,270)
    assert sub(170,7000,10000,25)[-1]==-5
    assert basis(400,280,50,50,9)==(450,330,7333,200,7000,225)
    assert inverse(1800,7000,200,800)==(1000,700,20,80)
    assert residual(500,3000,100,50)==(150,350,50,300,350)
    assert residual(500,3000,200,50)[2]==-50
    assert ledger(100,70,[(30,20,60,40),(40,30,20,50)])==[(130,90),(110,110)]
    assert ratio(250,1,2,2,180,50)==(50,100,100,20)
    for fn,args in [(sub,(171,7000,10000,300)),(inverse,(1801,7000,200,800)),(ratio,(251,1,2,2,180,50))]:
        try:fn(*args)
        except AssertionError:pass
        else:raise AssertionError('fraction accepted')
    print('six independent rational arithmetic mechanisms verified')
if __name__=='__main__':verify()
