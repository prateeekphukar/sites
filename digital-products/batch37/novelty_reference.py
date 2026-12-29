"""Independent fictional signage arithmetic, no actual player or scheduling."""
def periodic(e,L,o,d,a,b):
    starts=[s for s in range(e+o,b,L) if a<=s and s+d<=b]
    return len(starts),starts[0] if starts else None,starts[-1] if starts else None
def airtime(durations,counts):
    times=[sum([d]*c) for d,c in zip(durations,counts)]
    return times[0],sum(times),times[0]*10000//sum(times),counts[0]*10000//sum(counts)
def nested(a,m,b,n,c,p,r):
    child=[b]*n+[c]*p;root=[a]*m+child*r
    return sum(child),len(child),sum(root),len(root)
def partition(L,b0,b1,pb,c0,c1,pc):
    out=[0,0,0,0]
    for t in range(L):
        B=b0<=t<b1;C=c0<=t<c1
        if not B and not C:out[0]+=1
        elif B and not C:out[1]+=1
        elif C and not B:out[2]+=1
        else:out[1 if pb>pc else 2 if pc>pb else 3]+=1
    return tuple(out)+(sum(out),)
def phase(L,a,b,tol):
    pa=a%L;pb=b%L;d=abs(pa-pb)
    circ=min(abs(pa-pb),abs(pa-pb+L),abs(pa-pb-L))
    return pa,pb,d,circ,circ<=tol
def delta(old,new,terminal=None,opening=None):
    if terminal is None:
        assert opening is None and new>=old
        return new-old,0,new-old
    assert terminal>=old and opening==0 and new>=opening
    pre=terminal-old;post=new-opening
    return pre,post,pre+post
def verify():
    assert periodic(0,60,10,8,17,137)==(1,70,70)
    assert periodic(0,60,10,8,17,138)==(2,70,130)
    assert periodic(0,60,10,8,11,18)==(0,None,None)
    assert airtime([10,15,5],[2,1,2])==(20,45,4444,4000)
    assert nested(10,2,5,3,7,1,2)==(22,4,64,10)
    assert partition(120,20,80,2,50,100,1)==(40,60,20,0,120)
    assert partition(120,20,80,1,50,100,1)==(40,30,20,30,120)
    assert phase(60000,59500,500,1000)==(59500,500,59000,1000,True)
    assert delta(100,120)==(20,0,20)
    assert delta(100,20,130,0)==(30,20,50)
    print('six independent fictional signage arithmetic mechanisms verified')
if __name__=='__main__':verify()
