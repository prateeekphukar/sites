"""Independent abstract resource record checks; no actual time, booking, people or treatment recommendations."""
from itertools import permutations
def occupancy(s,a,g,f,c):
    assert s>=0 and min(a,f)>0 and min(g,c)>=0
    ticks=set(range(s,s+a+g+f+c))
    released=set(range(s+a,s+a+g))
    return s+a,s+a+g,s+a+g+f+c,len(ticks),len(ticks-released),len(released)
def grid(a,b,c,d,D,g,o):
    assert 0<=a<=b and 0<=c<=d and D>0 and g>0 and o>=0
    lo,hi=max(a,c),min(b,d)
    choices=[s for s in range(o,max(o,hi-D+1),g) if lo<=s and s+D<=hi]
    return lo,hi,len(choices),choices[0] if choices else None,choices[-1] if choices else None
def matching(allowed,claim):
    assert len(allowed)==3 and all(len(x)==3 and all(type(y)==int and y in (0,1) for y in x) for x in allowed)
    labels=('X','Y','Z')
    assert len(claim)==3 and set(claim)==set(labels)
    feasible=[p for p in permutations(labels) if all(allowed[i][labels.index(x)] for i,x in enumerate(p))]
    return len(feasible),feasible[0] if feasible else ('NONE',)*3,tuple(claim) in feasible
def parallel(s,A,B,C,obsB,resources):
    assert s>=0 and min(A,B,C)>0 and len(resources)==3 and resources[2] not in resources[:2]
    z=s+A;b=z+B;c=s+C
    L=set(range(s,b));R=set(range(s,c))
    return z,z,b,c,len(L|R),len(L)+len(R),len(L&R),int(obsB!=z)
def snapshot(default,provider,appointment,historical,old_v,new_v):
    assert min(default,historical)>0 and old_v!=new_v
    assert all(v=='NONE' or type(v)==int and v>0 for v in (provider,appointment))
    if appointment!='NONE':v,kind=appointment,'appointment'
    elif provider!='NONE':v,kind=provider,'provider'
    else:v,kind=default,'default'
    return v,kind,historical,v-historical
def addons(base,eligible,included,qty,unit):
    assert base>0 and len(eligible)==len(included)==len(qty)==len(unit)==3
    assert all(type(x)==int and x in (0,1) for x in [*eligible,*included]) and all(0<=q<=100 for q in qty) and all(u>0 for u in unit)
    assert all(e or not q for e,q in zip(eligible,qty))
    extras=tuple(sum(u for _ in range(q)) if not f else 0 for f,q,u in zip(included,qty,unit))
    return extras,sum(extras),base+sum(extras),sum(qty),sum(q for f,q in zip(included,qty) if f)
def verify():
    assert occupancy(10,15,30,10,5)==(25,55,70,60,30,30)
    assert occupancy(0,1,0,1,0)==(1,1,2,2,2,0)
    assert occupancy(10,1,5,2,0)==(11,16,18,8,3,5)
    assert grid(10,90,25,100,30,15,0)==(25,90,3,30,60)
    assert grid(10,90,25,100,70,15,0)==(25,90,0,None,None)
    assert grid(10,20,20,30,1,1,0)==(20,20,0,None,None)
    M=[[1,1,0],[0,1,1],[1,0,1]]
    assert matching(M,['X','Y','Z'])==(2,('X','Y','Z'),True)
    assert matching(M,['Y','X','Z'])==(2,('X','Y','Z'),False)
    assert matching([[1,0,0]]*3,['X','Y','Z'])==(0,('NONE',)*3,False)
    assert parallel(10,20,35,40,30,['R1','R1','R2'])==(30,30,65,50,55,95,40,0)
    assert parallel(10,20,35,40,29,['R1','R1','R2'])==(30,30,65,50,55,95,40,1)
    assert parallel(0,1,2,9,1,['R1','R1','R2'])==(1,1,3,9,9,12,3,0)
    assert snapshot(45,60,'NONE',45,'R1','R2')==(60,'provider',45,15)
    assert snapshot(45,60,50,45,'R1','R2')==(50,'appointment',45,5)
    assert snapshot(45,'NONE','NONE',60,'R1','R2')==(45,'default',60,-15)
    assert addons(40,[1,1,1],[1,0,0],[1,2,0],[10,5,8])==((0,10,0),10,50,3,1)
    assert addons(40,[1,1,1],[0,0,0],[0,0,0],[10,5,8])==((0,0,0),0,40,0,0)
    assert addons(1,[1,1,1],[1,1,1],[2,2,2],[1,2,3])==((0,0,0),0,1,6,6)
    bad=[(occupancy,(10,15,-1,10,5)),(grid,(10,90,25,100,30,0,0)),(matching,(M,['X','X','Z'])),(parallel,(10,20,35,40,30,['R1','R1','R1'])),(snapshot,(45,60,0,45,'R1','R2')),(addons,(40,[1,0,1],[1,0,0],[1,2,0],[10,5,8]))]
    for fn,args in bad:
        try:fn(*args)
        except AssertionError:pass
        else:raise AssertionError((fn,args))
    print('18 exact synthetic resource examples and six invalid gates passed')
if __name__=='__main__':verify()
