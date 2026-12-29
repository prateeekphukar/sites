"""Independent arithmetic counterexamples; actual format tests remain separate."""
from math import ceil
def cells(a,b):return set(range(a,b))
def verify():
    # Exact total can still be assigned to the wrong reporting period.
    work=cells(1410,1470);before=cells(1410,1440);after=cells(1440,1470)
    breaks=cells(1420,1440)|cells(1430,1450)
    net=work-breaks
    assert (len(net&before),len(net&after),len(net))==(10,20,30)
    assert 30+0==len(net) and (30,0)!=(len(net&before),len(net&after))
    # Overlap is not additional elapsed work, nor assignable by assumption.
    p,q=cells(0,60),cells(30,90)
    assert (len(p|q),len(p&q),len(p-q),len(q-p))==(90,30,30,30)
    assert len(p)+len(q)==120
    # Same increment but aggregation level differs.
    durations=[7,7];inc=15
    assert (sum(durations),sum(ceil(m/inc)*inc for m in durations),ceil(sum(durations)/inc)*inc)==(14,30,15)
    # Effective rate windows preserve actual time. Fictional points, not payment.
    session=cells(0,60);v1=cells(0,30);v2=cells(30,60)
    assert v1|v2==session and not v1&v2
    assert len(session&v1)*2+len(session&v2)*3==150!=len(session)*3
    # Expired carry changes available time despite same original balance.
    cutoff=10;cohorts=[(40,10),(40,11)]
    expired=sum(m for m,e in cohorts if e<=cutoff)
    active=sum(m for m,e in cohorts if e>cutoff)
    cap=60;fresh=60;use=90
    carry=min(active,cap)
    assert (expired,carry,carry+fresh-use)==(40,40,10)
    assert min(80,cap)+fresh-use==30
    # Replacement segments are a new total; correction signed delta only.
    prior=60;parts=[20,35];new=sum(parts)
    assert (new,new-prior)==(55,-5) and prior+new==115
    return "six distinct arithmetic mechanisms demonstrated"
if __name__=="__main__":print(verify())
